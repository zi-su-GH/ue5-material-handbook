#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""材质函数分册生成器。

数据源：
  _tools/data/mf_full.json      —— 481 个函数的实读数据（引脚、默认值、描述、内部调用）
  _tools/data/mf_d_select.json  —— D 名单与入选依据（按规则算出，可复现）
  cache/mf_cn.py                —— D 篇的中文名与用途句

D_常用函数（83 篇）：引脚表 + 引擎描述 + 用途句
E_函数清单（398 篇）：路径 + 引脚名，用途待补

用法:
  python _tools/gen_mf.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "_tools", "data")
D_DIR = os.path.join(ROOT, "D_常用函数")
E_DIR = os.path.join(ROOT, "E_函数清单")
IDX = os.path.join(ROOT, "00_总纲", "0I_材质函数索引.md")

TYPE_MAP = {"VECTOR3": "Vector3", "VECTOR2": "Vector2", "VECTOR4": "Vector4",
            "SCALAR": "Scalar", "TEXTURE2D": "Texture2D", "STATICBOOL": "StaticBool",
            "MATERIALATTRIBUTES": "MaterialAttributes", "TEXTURE2DARRAY": "Texture2DArray",
            "TEXTURECUBE": "TextureCube", "TEXTUREEXTERNAL": "TextureExternal",
            "VOLUMETEXTURE": "VolumeTexture", "SPARSEVOLUMETEXTURE": "SparseVolumeTexture"}

D_BODY = """# {no} · {cn} {en}

> 路径 `{pkg}`
> 目录 `{dir}` · {nin} 入 {nout} 出 · {nodes} 个内部节点
> 引擎描述：{desc}
> 入选依据：{why}

---

## 1. 用途

{purpose}

## 2. 输入引脚（实读）

{inputs}

## 3. 输出引脚（实读）

{outputs}

## 4. 内部结构

{structure}

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
"""

E_BODY = """# {no} · {name}

> 路径 `{pkg}`
> 目录 `{dir}` · {nin} 入 {nout} 出 · {nodes} 个内部节点
> 菜单可见：{expose}

## 1. 用途

{purpose}

{entry}

## 2. 输入引脚（实读）

{note}

{inputs}

## 3. 输出引脚（实读）

{outputs}

## 4. 内部构成

{structure}

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · {src}*
"""


def load(name):
    return json.load(open(os.path.join(DATA, name), encoding="utf-8"))


def dir_of(pkg):
    return pkg.replace("/Engine/Functions/", "").rsplit("/", 1)[0]


def real_inputs(r):
    return [x for x in r["inputs"] if not x["n"].startswith("---")]


def fmt_default(d):
    if not d:
        return "—"
    vals = d[:4]
    if len(set(vals)) == 1:
        return f"`{vals[0]:g}`"
    return "`(" + ", ".join(f"{v:g}" for v in vals) + ")`"


def escape(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


try:
    sys.path.insert(0, DATA)
    from mf_zh import ZH
except Exception as _e:
    print("  [WARN] 中文对照表加载失败:", _e)
    ZH = {}


def zh(text):
    """引擎说明转中文。查不到回退英文，不静默丢。"""
    t = " ".join((text or "").split())
    if not t:
        return ""
    return ZH.get(t, t)


def const_name(v):
    """把常见常量换成符号，读起来省事。"""
    for val, sym in ((2.718281828, "e"), (3.14159265, "π"), (6.2831853, "2π")):
        if abs(abs(v) - val) < 1e-3:
            return ("-" if v < 0 else "") + sym
    return f"{v:g}"



VALUE_TYPES = {
    1: "Scalar", 2: "Vector2", 4: "Vector3", 8: "Vector4", 15: "Float（任意）",
    16: "Texture2D", 32: "TextureCube", 64: "Texture2DArray", 128: "TextureCubeArray",
    256: "VolumeTexture", 512: "StaticBool", 1024: "Unknown", 2048: "MaterialAttributes",
    4096: "TextureExternal", 8192: "TextureVirtual", 16384: "SparseVolumeTexture",
    131072: "Substrate", 262144: "LWCScalar", 524288: "LWCVector2",
    1048576: "LWCVector3", 2097152: "LWCVector4",
}


def type_name(code):
    """EMaterialValueType 是位标志，15 是 Float1|2|3|4 = 任意浮点。"""
    if code in VALUE_TYPES:
        return VALUE_TYPES[code]
    if code <= 0:
        return "—"
    names = [n for bit, n in VALUE_TYPES.items() if code & bit]
    return " | ".join(names) if names else f"0x{code:x}"


def label_of(n, dup=None):
    """节点在链路里的可读名。常量带值，输入带引脚名，重名节点加 #尾号。"""
    t = n["t"]
    p = n.get("p") or {}
    tail = ""
    if dup and dup.get(t, 0) > 1:
        tail = "#" + n["id"].rsplit("_", 1)[-1]
    if t == "Constant3Vector" and "constant" in p:
        v = p["constant"]
        return f"常量 ({v[0]:g}, {v[1]:g}, {v[2]:g})"
    if t == "Constant2Vector" and "r" in p:
        return f"常量 ({p.get('r')}, {p.get('g')})"
    if t == "Constant" and "r" in p:
        try:
            return f"常量 {const_name(float(p['r']))}"
        except (TypeError, ValueError):
            return f"常量 {p['r']}"
    if t == "FunctionInput":
        return f"输入 `{n.get('n', '')}`"
    if t == "FunctionOutput":
        return f"输出 `{n.get('o', '')}`"
    return f"`{t}{tail}`"


def graph_maps(nodes):
    """从实读的节点图算出：每个输入引脚流到哪、每个输出来自哪、全部连线。"""
    by_id = {n["id"]: n for n in nodes}
    import collections as _c
    dup = _c.Counter(n["t"] for n in nodes)
    in_usage, out_src, edges = {}, {}, []
    # 按「下游节点」在画布上的位置排序，同一个节点的几条输入会连在一起，读起来成块
    order = {n["id"]: i for i, n in enumerate(
        sorted(nodes, key=lambda x: (x.get("y", 0), x.get("x", 0))))}
    pending = []
    for n in nodes:
        for e in n.get("in", []):
            if not e or not e[0]:
                continue
            src = by_id.get(e[0])
            if not src:
                continue
            pin = e[2] if len(e) > 2 and e[2] and e[2] != "None" else ""
            dst_label = label_of(n, dup)
            if n["t"] == "FunctionOutput":
                target = f"输出 `{n.get('o', '')}`"
            else:
                target = f"{dst_label}.{pin}" if pin else dst_label
            pending.append((order.get(n["id"], 0), f"{label_of(src, dup)} → {target}"))
            if src["t"] == "FunctionInput":
                in_usage.setdefault(src.get("n", ""), []).append(target)
            if n["t"] == "FunctionOutput":
                out_src[n.get("o", "")] = label_of(src, dup)
    edges = [t for _, t in sorted(pending, key=lambda x: x[0])]
    return in_usage, out_src, edges


def inputs_table(ins, usage=None):
    rows = [r for r in ins if not r["n"].startswith("---")]
    if not rows:
        return "无输入引脚。"
    usage = usage or {}
    note = ("「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，"
            "`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。\n\n")
    # 引擎把引脚说明全留空时，整列省掉，别摆一列「—」
    has_desc = any((r["x"] or "").strip() for r in rows)
    head = "| 引脚 | 类型 | 默认 | 内部去向 |" + (" 说明 |" if has_desc else "")
    sep = "|---|---|---|---|" + ("---|" if has_desc else "")
    out = [head, sep]
    for r in rows:
        t = TYPE_MAP.get(r["t"], r["t"].title())
        no_default = t in ("Texture2D", "Texture2DArray", "TextureCube", "VolumeTexture",
                           "MaterialAttributes", "SparseVolumeTexture")
        d = "—" if no_default else fmt_default(r["d"])
        use = usage.get(r["n"], [])
        if use:
            import collections as _c
            agg = _c.Counter(use)
            items = [f"{k} ×{v}" if v > 1 else k for k, v in agg.items()]
            if len(items) > 3:
                use_s = "、".join(items[:3]) + f" 等 {len(items)} 处"
            else:
                use_s = "、".join(items)
        else:
            use_s = "未接线"
        row = f"| `{r['n']}` | {t} | {d} | {use_s} |"
        if has_desc:
            row += f" {escape(zh(r['x'])) or '—'} |"
        out.append(row)
    return note + "\n".join(out)


def outputs_table(outs, src=None, types=None):
    if not outs:
        return "无输出引脚。"
    src = src or {}
    types = types or {}
    has_desc = any((r["x"] or "").strip() for r in outs)
    head = "| 引脚 | 类型 | 来源 |" + (" 说明 |" if has_desc else "")
    sep = "|---|---|---|" + ("---|" if has_desc else "")
    out = [head, sep]
    for r in outs:
        row = f"| `{r['n']}` | {type_name(types.get(r['n'], 0))} | {src.get(r['n'], '—')} |"
        if has_desc:
            row += f" {escape(zh(r['x'])) or '—'} |"
        out.append(row)
    return "\n".join(out)


def structure_section(nodes, calls, notes):
    """§4 的正文：节点构成 + 关键参数 + 内部链路。全部来自实读图。"""
    if not nodes:
        return notes or "没有采到节点图。"
    import collections
    cnt = collections.Counter(n["t"] for n in nodes)
    comp = "、".join(f"`{t}` ×{k}" for t, k in cnt.most_common())
    parts = [f"共 {len(nodes)} 个节点：{comp}。"]

    params, seen, consts = [], {}, {}
    for n in nodes:
        p = n.get("p") or {}
        t = n["t"]
        if "parameter_name" in p:
            name = p["parameter_name"]
            val = p.get("default_value")
            if isinstance(val, (int, float)):
                seen.setdefault(name, set()).add(round(float(val), 4))
            else:
                seen.setdefault(name, set())
        elif "constant" in p and t == "Constant3Vector":
            v = p["constant"]
            params.append(f"`{t}` = ({v[0]:g}, {v[1]:g}, {v[2]:g})")
        elif "r" in p and t == "Constant":
            try:
                cv = const_name(float(p["r"]))
            except (TypeError, ValueError):
                cv = str(p["r"])
            consts[cv] = consts.get(cv, 0) + 1
    for cv, cnt in consts.items():
        params.append(f"`Constant` = {cv}" + (f" ×{cnt}" if cnt > 1 else ""))
    for name, vals in seen.items():
        if vals:
            shown = " / ".join(f"{v:g}" for v in sorted(vals))
            extra = "（同名节点默认值不一致）" if len(vals) > 1 else ""
            params.append(f"参数 `{name}` = {shown}{extra}")
        else:
            params.append(f"参数 `{name}`")
    if params:
        parts.append("关键参数：" + "；".join(params[:14]) +
                     (f"；等 {len(params)} 项" if len(params) > 14 else "") + "。")

    if calls:
        parts.append("内部调用：" + "、".join(f"`{c}`" for c in sorted(set(calls))) + "。")

    tex = sum(1 for n in nodes if n["t"].startswith("TextureSample"))
    if tex:
        parts.append(f"纹理采样节点 {tex} 个。")

    _, _, edges = graph_maps(nodes)
    if len(nodes) <= 30 and edges:
        body = "```\n" + "\n".join(edges) + "\n```"
        parts.append("全部连线（上游 → 下游.引脚）：\n\n" + body)
    elif edges:
        parts.append(f"连线 {len(edges)} 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。")

    text = "\n\n".join(parts)
    if notes:
        text += "\n\n" + notes
    return text



def e_inputs_table(ins):
    rows = [x for x in ins if not x["n"].startswith("---")]
    if not rows:
        return "无输入引脚。"
    has_desc = any((x["x"] or "").strip() for x in rows)
    head = "| 引脚 | 类型 | 默认 |" + (" 说明 |" if has_desc else "")
    sep = "|---|---|---|" + ("---|" if has_desc else "")
    out = [head, sep]
    for x in rows:
        t = TYPE_MAP.get(x["t"], x["t"].title())
        no_default = t in ("Texture2D", "Texture2DArray", "TextureCube", "VolumeTexture",
                           "MaterialAttributes", "SparseVolumeTexture")
        d = "—" if no_default else fmt_default(x["d"])
        row = f"| `{x['n']}` | {t} | {d} |"
        if has_desc:
            row += f" {escape(zh(x['x'])) or '—'} |"
        out.append(row)
    return "\n".join(out)


def e_outputs_table(outs, types=None):
    if not outs:
        return "无输出引脚。"
    types = types or {}
    has_desc = any((x["x"] or "").strip() for x in outs)
    head = "| 引脚 | 类型 |" + (" 说明 |" if has_desc else "")
    sep = "|---|---|" + ("---|" if has_desc else "")
    out = [head, sep]
    for x in outs:
        row = f"| `{x['n']}` | {type_name(types.get(x['n'], 0))} |"
        if has_desc:
            row += f" {escape(zh(x['x'])) or '—'} |"
        out.append(row)
    return "\n".join(out)


def e_purpose(r, indeg):
    """有引擎描述就用原文；没有就只陈述能确认的事实，不猜用途。"""
    desc = (r["desc"] or "").strip()
    ins = [x["n"] for x in r["inputs"] if not x["n"].startswith("---")]
    outs = [x["n"] for x in r["outputs"]]
    calls = sorted(set(r["calls"]))
    if desc:
        t = " ".join(desc.split())
        if t in ZH:
            return escape(ZH[t]) + "\n\n> 引擎写在函数资产上的说明，实读；中文是译的。", "引擎原文（中译）"
        return escape(desc) + "\n\n> 引擎写在函数资产上的原文，尚未翻译。", "引擎原文（英文）"

    def listing(names, limit=6):
        if not names:
            return ""
        shown = "、".join("`" + x + "`" for x in names[:limit])
        return "（" + shown + (" 等" if len(names) > limit else "") + "）"

    call_txt = ""
    if calls:
        shown = "、".join("`" + c + "`" for c in calls[:5])
        call_txt = "，调用了 " + shown + (" 等" if len(calls) > 5 else "")
    users = sorted({x["name"] for x in rows_all if r["name"] in x["calls"]})
    user_txt = ""
    if users:
        shown = "、".join("`" + u + "`" for u in users[:5])
        user_txt = ("它被 " + str(len(users)) + " 个函数调用：" + shown
                    + (" 等" if len(users) > 5 else "") + "。")
    else:
        user_txt = "没有别的 Engine 函数调用它，是给材质直接用的入口。"
    text = ("引擎没给这个函数写描述。能确认的是：它接收 "
            + str(len(ins)) + " 个输入" + listing(ins)
            + "，输出 " + str(len(outs)) + " 个" + listing(outs)
            + "，内部 " + str(r["nodes"]) + " 个节点" + call_txt
            + "。" + user_txt + "用途要看调用它的材质，这里不猜。")
    return text, "按结构陈述"


def fill_auto(path, mapping):
    if not os.path.exists(path):
        return None
    text = open(path, encoding="utf-8").read()
    for key, body in mapping.items():
        pat = re.compile(rf"(<!-- auto:{key} -->\n)(.*?)(<!-- /auto:{key} -->)", re.S)
        if not pat.search(text):
            print(f"  [WARN] 0I 缺少标记 auto:{key}")
            continue
        text = pat.sub(lambda m: m.group(1) + body + "\n" + m.group(3), text)
    return text


def main():
    rows = {r["name"]: r for r in load("mf_full.json")}
    sel = load("mf_d_select.json")
    gpath = os.path.join(DATA, "mf_graph.json")
    graph = json.load(open(gpath, encoding="utf-8")) if os.path.exists(gpath) else {}
    tp = os.path.join(DATA, "mf_outtypes.json")
    outtypes = json.load(open(tp, encoding="utf-8")) if os.path.exists(tp) else {}
    global rows_all
    rows_all = list(rows.values())

    # 编号稳定：已有条目沿用 mf_d_order.json 里的号，新增条目追加到最大号之后。
    # 不按排序 enumerate，否则插进一个新名字会把后面所有编号总体后移、全部链接失效。
    order_path = os.path.join(DATA, "mf_d_order.json")
    order = json.load(open(order_path, encoding="utf-8")) if os.path.exists(order_path) else {}
    nxt = max([int(v[1:]) for v in order.values()], default=0)
    for n in sel["names"]:
        if n not in order:
            nxt += 1
            order[n] = f"D{nxt:03d}"
            print(f"  [NEW] {n} -> {order[n]}")
    json.dump(dict(sorted(order.items(), key=lambda x: x[1])),
              open(order_path, "w", encoding="utf-8"), ensure_ascii=False, indent=0)

    indeg = {}
    for rr in rows.values():
        for c in set(rr["calls"]):
            indeg[c] = indeg.get(c, 0) + 1
    d_names = sorted(sel["names"], key=lambda n: order[n])
    dset = set(d_names)
    eorder_path = os.path.join(DATA, "mf_e_order.json")
    eorder = json.load(open(eorder_path, encoding="utf-8")) if os.path.exists(eorder_path) else {}
    e_names = sorted([n for n in eorder if n in rows and n not in dset], key=lambda n: eorder[n])

    try:
        sys.path.insert(0, DATA)
        from mf_cn import CN
    except Exception as e:
        print("  [WARN] 中文名表加载失败:", e)
        CN = {}

    os.makedirs(D_DIR, exist_ok=True)
    os.makedirs(E_DIR, exist_ok=True)

    written_d = written_e = 0
    d_rows = ["| 编号 | 函数 | 中文名 | 入/出 | 节点 | 目录 |", "|---|---|---|---|---|---|"]
    for i, n in enumerate(d_names, 1):
        r = rows[n]
        no = order[n]
        ent = CN.get(n, (n, "待补"))
        cn, purpose = ent[0], ent[1]
        notes = ent[2] if len(ent) > 2 and ent[2] else ""
        foot = "配法与坑见 §4" if len(ent) > 2 and ent[2] else "配法与坑待补"
        why = sel["why"].get(n, "人工判断")
        fname = f"{no}_{cn}_{n}.md"
        path = os.path.join(D_DIR, fname)
        ins = real_inputs(r)
        nodes = graph.get(n, [])
        usage, out_src, _ = graph_maps(nodes)
        if True:
            body = D_BODY.format(
                no=no, cn=cn, en=n, pkg=r["pkg"], dir=dir_of(r["pkg"]),
                nin=len(ins), nout=len(r["outputs"]), nodes=r["nodes"],
                desc=escape(zh(r["desc"])) or "（引擎未填）", why=why,
                purpose=purpose, inputs=inputs_table(r["inputs"], usage),
                outputs=outputs_table(r["outputs"], out_src, outtypes.get(n)),
                structure=structure_section(nodes, r["calls"], notes))
            open(path, "w", encoding="utf-8", newline="").write(body)
            written_d += 1
        d_rows.append(f"| [{no}](../D_常用函数/{fname}) | `{n}` | {cn} | "
                      f"{len(ins)}/{len(r['outputs'])} | {r['nodes']} | `{dir_of(r['pkg'])}` |")

    e_rows = ["| 编号 | 函数 | 入/出 | 目录 |", "|---|---|---|---|"]
    note = ("「说明」列是引擎写的原文，没写的直接省掉，不编。"
            "引脚名、类型、默认值都实读。")
    for i, n in enumerate(e_names, 1):
        r = rows[n]
        no = eorder[n]
        fname = f"{no}_{n}.md"
        path = os.path.join(E_DIR, fname)
        ins = real_inputs(r)
        purpose, src = e_purpose(r, indeg)
        entry = ("这个函数在材质函数菜单里可以直接拖出。" if r["expose"] else
                 "`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。")
        calls = sorted(set(r["calls"]))
        structure = f"内部节点 {r['nodes']} 个；" + (
            "调用了 " + "、".join(f"`{c}`" for c in calls) + "。" if calls else "没有调用其它函数。")
        body = E_BODY.format(no=no, name=n, pkg=r["pkg"], dir=dir_of(r["pkg"]),
                             nin=len(ins), nout=len(r["outputs"]), nodes=r["nodes"],
                             expose=str(bool(r["expose"])).lower(),
                             purpose=purpose, entry=entry, note=note,
                             inputs=e_inputs_table(r["inputs"]),
                             outputs=e_outputs_table(r["outputs"], outtypes.get(n)),
                             structure=structure, src=src)
        open(path, "w", encoding="utf-8", newline="").write(body)
        written_e += 1
        e_rows.append(f"| [{no}](../E_函数清单/{fname}) | `{n}` | "
                      f"{len(ins)}/{len(r['outputs'])} | `{dir_of(r['pkg'])}` |")

    new_idx = fill_auto(IDX, {"d": "\n".join(d_rows), "e": "\n".join(e_rows)})
    changed = False
    if new_idx is not None:
        old = open(IDX, encoding="utf-8").read()
        if new_idx != old:
            open(IDX, "w", encoding="utf-8", newline="").write(new_idx)
            changed = True

    print(f"D 新写 {written_d}（共 {len(d_names)} = {len(d_names)/len(rows)*100:.1f}%），"
          f"E 新写 {written_e}（共 {len(e_names)}），0I 表{'已刷新' if changed else '无变化'}")


if __name__ == "__main__":
    main()