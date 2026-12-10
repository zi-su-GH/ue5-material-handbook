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

## 4. 备注

{notes}

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · {foot}*
"""

E_BODY = """# {no} · {name}

> 路径 `{pkg}`
> 目录 `{dir}` · {nin} 入 {nout} 出 · {nodes} 个内部节点

## 1. 用途

> 自动生成条目。引脚名已有，用途解读待补。

## 2. 引脚

### 输入

| 引脚 | 类型 |
|---|---|
{inputs}

### 输出

| 引脚 |
|---|
{outputs}

---

*生成于 2026-12-09 · 待补*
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


def inputs_table(ins):
    rows = [r for r in ins if not r["n"].startswith("---")]
    if not rows:
        return "无输入引脚。"
    out = ["| 引脚 | 类型 | 默认 | 说明 |", "|---|---|---|---|"]
    for r in rows:
        t = TYPE_MAP.get(r["t"], r["t"].title())
        no_default = t in ("Texture2D", "Texture2DArray", "TextureCube", "VolumeTexture",
                           "MaterialAttributes", "SparseVolumeTexture")
        d = "—" if no_default else fmt_default(r["d"])
        out.append(f"| `{r['n']}` | {t} | {d} | {escape(r['x']) or '—'} |")
    return "\n".join(out)


def outputs_table(outs):
    if not outs:
        return "无输出引脚。"
    out = ["| 引脚 | 说明 |", "|---|---|"]
    for r in outs:
        out.append(f"| `{r['n']}` | {escape(r['x']) or '—'} |")
    return "\n".join(out)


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

    d_names = sorted(sel["names"], key=lambda n: order[n])
    dset = set(d_names)
    e_names = sorted([n for n in rows if n not in dset],
                     key=lambda n: (dir_of(rows[n]["pkg"]), n))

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
        notes = ent[2] if len(ent) > 2 and ent[2] else \
            "说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。"
        foot = "配法与坑见 §4" if len(ent) > 2 and ent[2] else "配法与坑待补"
        why = sel["why"].get(n, "人工判断")
        fname = f"{no}_{cn}_{n}.md"
        path = os.path.join(D_DIR, fname)
        ins = real_inputs(r)
        if not os.path.exists(path):
            body = D_BODY.format(
                no=no, cn=cn, en=n, pkg=r["pkg"], dir=dir_of(r["pkg"]),
                nin=len(ins), nout=len(r["outputs"]), nodes=r["nodes"],
                desc=escape(r["desc"]) or "（引擎未填）", why=why,
                purpose=purpose, inputs=inputs_table(r["inputs"]),
                outputs=outputs_table(r["outputs"]), notes=notes, foot=foot)
            open(path, "w", encoding="utf-8", newline="").write(body)
            written_d += 1
        d_rows.append(f"| [{no}](../D_常用函数/{fname}) | `{n}` | {cn} | "
                      f"{len(ins)}/{len(r['outputs'])} | {r['nodes']} | `{dir_of(r['pkg'])}` |")

    e_rows = ["| 编号 | 函数 | 入/出 | 目录 |", "|---|---|---|---|"]
    for i, n in enumerate(e_names, 1):
        r = rows[n]
        no = f"E{i:03d}"
        fname = f"{no}_{n}.md"
        path = os.path.join(E_DIR, fname)
        ins = real_inputs(r)
        if not os.path.exists(path):
            it = "\n".join(f"| `{x['n']}` | {TYPE_MAP.get(x['t'], x['t'].title())} |" for x in ins) or "| 无 | — |"
            ot = "\n".join(f"| `{x['n']}` |" for x in r["outputs"]) or "| 无 |"
            body = E_BODY.format(no=no, name=n, pkg=r["pkg"], dir=dir_of(r["pkg"]),
                                 nin=len(ins), nout=len(r["outputs"]), nodes=r["nodes"],
                                 inputs=it, outputs=ot)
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