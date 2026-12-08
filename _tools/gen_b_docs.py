#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 B 基础版单篇文档。

数据源：
  _tools/data/b_series_pins.json   —— 每个类的实读引脚
  _tools/data/aliases.json         —— 重定向别名与抽象类（实读比对节点真实类名得到）
  materials_index.json             —— 编号 / 中文名 / 分组

只生成索引里 built=False 的条目。两遍：先写正文，再补页脚。
生成后跑 refold.py 才有折叠。

用法:
  python _tools/gen_b_docs.py          生成缺的
  python _tools/gen_b_docs.py --force  全部重写
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "_tools", "data")
OUT = os.path.join(ROOT, "B_基础版")

BODY = """# {no} · {cn} {en}

> 路径 `{path}` · 分组 {group} · 输出 {out_line}
> 一句话：{one_line}
> 数据源：类路径 / 父类 / 引脚 = 反射实读（高）；分组 = 语义归纳（中）；中文名 = 术语表机译（中）；解释与坑 = 待补。

---

## 1. 用途

{note}

## 2. 引脚与属性（实读）

### 2.1 输入引脚

{inputs}

### 2.2 输出引脚

{outputs}

### 2.3 可编辑属性

> 属性与默认值待实读。

## 4. 坑与自检

### 4.1 坑

> 调参经验待补。

### 4.2 自检 3 问

1. 这个节点解决的是我当前的问题，还是「看起来该用」？
2. 它的输入引脚都接上了吗？没接的引脚会吃默认值。
3. 加完前后对一下，效果真的变了吗？

## 5. 附录 · 元数据

| 项 | 值 |
|---|---|
| 类路径 | `{path}` |
| 父类 | `{parent}` |
| 分组（本工程） | {group} |
| 输入引脚 | {meta_in} |
| 输出引脚 | {meta_out} |
| 可信度 | 类路径 / 父类 / 引脚 = 高；分组 = 中；中文名 = 中（机译）；解释 = 待补 |

<!-- footer-index -->

---

<!-- auto:footer -->
<!-- /auto:footer -->

*生成于 2026-12-08 · 正文待补*
"""

NOTE_PLAIN = "> 自动生成条目。本页只有实读的引脚与元数据，用途解释待补。"

NOTE_ALIAS = """> **这是重定向别名，名字不可用。** 按 `{en}` 这个名字添加会失败（MCP 报 `UNKNOWN_TYPE: Unknown node type`）；能创建出来的是 `{target}`。别名只存在于反射绑定层，编辑器里显示的是 `{target}` 节点。{ref}

> 自动生成条目。本页只有实读的引脚与元数据，用途解释待补。"""

NOTE_ABSTRACT = """> **这是抽象基类。** 添加它会失败，引擎日志报 `Class which was marked abstract was trying to be loaded`。此条仅为反射清单的完整性保留，实际不可添加。

> 自动生成条目。本页只有实读的引脚与元数据。"""


def existing_map():
    m = {}
    if not os.path.isdir(OUT):
        return m
    for f in os.listdir(OUT):
        mm = re.match(r"^(B\d{3})_", f)
        if mm and f.endswith(".md"):
            m[mm.group(1)] = f
    return m


def pin_label(n):
    return "`（无名主引脚）`" if n == "" else f"`{n}`"


def pins_table(names):
    if not names:
        return "无。"
    rows = ["| # | 引脚 |", "|---|---|"]
    for i, n in enumerate(names, 1):
        rows.append(f"| {i} | {pin_label(n)} |")
    return "\n".join(rows)


def meta_pins(names):
    if not names:
        return "无"
    return "、".join(n if n == "" else f"`{n}`" for n in names)


def out_line(names):
    if not names:
        return "无"
    if names == [""]:
        return "1 个（无名）"
    shown = ["主输出" if n == "" else n for n in names]
    return f"{len(names)} 个（" + " / ".join(shown) + "）"


def footer_for(no, files, idxmap):
    def ref(n):
        if n not in idxmap:
            return "—"
        f = files.get(n)
        label = f"{n} {idxmap[n]['en']}"
        return f"[{label}]({f})" if f else label

    i = int(no[1:])
    return (f"> **编号 {no}** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ "
            f"[0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ "
            f"[0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ "
            f"[0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ "
            f"上一篇 {ref(f'B{i - 1:03d}')} ｜ 下一篇 {ref(f'B{i + 1:03d}')}")


def main():
    force = "--force" in sys.argv
    pins = json.load(open(os.path.join(DATA, "b_series_pins.json"), encoding="utf-8"))
    aliases = json.load(open(os.path.join(DATA, "aliases.json"), encoding="utf-8"))
    idx = json.load(open(os.path.join(ROOT, "materials_index.json"), encoding="utf-8"))
    items = [i for i in idx["items"] if i["no"].startswith("B")]
    idxmap = {i["no"]: i for i in items}
    by_en = {i["en"]: i for i in items}
    gname = {i["group"]: i["groupName"] for i in idx["items"]}
    abs_set = set(aliases.get("abstract", []))
    alias_map = aliases.get("alias", {})

    files = existing_map()

    def want_name(i):
        return f"{i['no']}_{i['cn']}_{i['en']}.md"

    def is_auto(fname):
        path = os.path.join(OUT, fname) if fname else ""
        return bool(path) and os.path.exists(path) and "生成于 2026-12-08" in open(path, encoding="utf-8").read()

    todo = [i for i in items
            if force or not i["built"]
            or is_auto(files.get(i["no"], ""))
            or not os.path.exists(os.path.join(OUT, want_name(i)))]

    written = 0
    for item in todo:
        en = item["en"]
        p = pins.get(en)
        if not p:
            print(f"  [SKIP] {item['no']} {en} 无引脚数据")
            continue
        inputs, outputs = p.get("in", []), p.get("out", [])
        if en in abs_set:
            note = NOTE_ABSTRACT
        elif en in alias_map:
            target = alias_map[en]
            t = by_en.get(target)
            ref = f"同一节点看 [{t['no']} {target}]({want_name(t)})。" if t else ""
            note = NOTE_ALIAS.format(en=en, target=target, ref=ref)
        else:
            note = NOTE_PLAIN
        text = BODY.format(
            no=item["no"], cn=item["cn"], en=en, path=p["path"], parent=p["parent"],
            group=gname.get(item["group"], item["group"]),
            out_line=out_line(outputs),
            one_line=f"{gname.get(item['group'], '')}组，{len(inputs)} 个输入、{len(outputs)} 个输出。",
            note=note, nin=len(inputs), nout=len(outputs),
            inputs=pins_table(inputs), outputs=pins_table(outputs),
            meta_in=meta_pins(inputs), meta_out=meta_pins(outputs),
        )
        fname = want_name(item)
        with open(os.path.join(OUT, fname), "w", encoding="utf-8", newline="") as f:
            f.write(text)
        files[item["no"]] = fname
        written += 1

    patched = 0
    for no, fname in list(files.items()):
        path = os.path.join(OUT, fname)
        if not os.path.exists(path):
            continue
        text = open(path, encoding="utf-8").read()
        pat = re.compile(r"(<!-- auto:footer -->\n)(.*?)(<!-- /auto:footer -->)", re.S)
        if not pat.search(text):
            continue
        body = footer_for(no, files, idxmap)
        new = pat.sub(lambda m: m.group(1) + body + "\n" + m.group(3), text)
        if new != text:
            open(path, "w", encoding="utf-8", newline="").write(new)
            patched += 1

    print(f"生成 {written} 篇，补页脚 {patched} 篇（别名 {len(alias_map)} 个，抽象 {len(abs_set)} 个）")
    return 0


if __name__ == "__main__":
    sys.exit(main())