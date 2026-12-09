#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""材质函数分册生成器。

D 系列（D_材质函数/）：手写，编号与文件名在此硬编码，脚本不覆盖已存在的 D 篇。
E 系列（E_材质函数/）：自动生成，只含路径与目录，正文待补。

产出：
  E_材质函数/E001_*.md ...
  00_总纲/0I_材质函数索引.md 的 D/E 两张表（auto 块）

用法:
  python _tools/gen_mf.py           生成缺的 E 篇 + 刷新 0I 表
  python _tools/gen_mf.py --dry     只报数量
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCAN = os.path.join(ROOT, "_tools", "data", "mf_scan.json")
D_DIR = os.path.join(ROOT, "D_材质函数")
E_DIR = os.path.join(ROOT, "E_材质函数")
IDX = os.path.join(ROOT, "00_总纲", "0I_材质函数索引.md")

# D 系列：常用函数，手写。name, 中文名, 所在目录（不含 .uasset）
D_LIST = [
    ("WorldAlignedTexture", "世界对齐纹理", "Engine_MaterialFunctions01/Texturing"),
    ("WorldAlignedNormal", "世界对齐法线", "Engine_MaterialFunctions01/Texturing"),
    ("ParallaxOcclusionMapping", "视差遮蔽映射", "Engine_MaterialFunctions01/Texturing"),
    ("DetailTexturing", "细节纹理", "Engine_MaterialFunctions01/Texturing"),
    ("TriplanarCameraVector", "三平面相机向量", "Engine_MaterialFunctions01/Texturing"),
    ("TextureCropping", "纹理裁剪", "Engine_MaterialFunctions01/Texturing"),
    ("FlattenNormal", "压平法线", "Engine_MaterialFunctions01/Texturing"),
    ("LinearGradient", "线性渐变", "Engine_MaterialFunctions01/Gradient"),
    ("RadialGradientExponential", "指数径向渐变", "Engine_MaterialFunctions01/Gradient"),
    ("CheapContrast", "廉价对比度", "Engine_MaterialFunctions01/ImageAdjustment"),
]

E_BODY = """# {no} · {name}

> 路径 `/Engine/Functions/{rel}`
> 目录 `{dir}`
> 一句话：自动生成条目，用途待补。

## 1. 用途

> 自动生成条目。这是引擎自带的材质函数，本页只有路径与所在目录，用途、输入输出待补。

## 2. 输入输出

> 待实读（`get_material_info info=function`）。

## 3. 坑与自检

> 调参经验待补。

---

*生成于 2026-12-09 · 待补*
"""


def scan():
    rows = json.load(open(SCAN, encoding="utf-8"))
    return rows


def build_e(rows):
    """排除 D 名单与同名副本，按 目录 → 函数名 排序编号。"""
    d_names = {n for n, _, _ in D_LIST}
    seen = set()
    out = []
    for r in sorted(rows, key=lambda x: (x["dir"], x["name"])):
        if r["name"] in d_names or r["name"] in seen:
            continue
        seen.add(r["name"])
        out.append(r)
    return out


def names_table_d():
    rows = ["| 编号 | 函数 | 中文名 | 目录 |", "|---|---|---|---|"]
    for i, (name, cn, d) in enumerate(D_LIST, 1):
        rows.append(f"| [{i:03d}](../D_材质函数/D{i:03d}_{cn}_{name}.md) | `{name}` | {cn} | `{d}` |")
    return "\n".join(rows)


def names_table_e(entries):
    rows = ["| 编号 | 函数 | 目录 |", "|---|---|---|"]
    for i, r in enumerate(entries, 1):
        rows.append(f"| E{i:03d} | `{r['name']}` | `{r['dir']}` |")
    return "\n".join(rows)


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
    dry = "--dry" in sys.argv
    rows = scan()
    entries = build_e(rows)
    if dry:
        print(f"扫描 {len(rows)}，D {len(D_LIST)}，E 待生成 {len(entries)}")
        return 0

    os.makedirs(E_DIR, exist_ok=True)
    written = 0
    for i, r in enumerate(entries, 1):
        no = f"E{i:03d}"
        fname = f"{no}_{r['name']}.md"
        path = os.path.join(E_DIR, fname)
        if os.path.exists(path):
            continue
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(E_BODY.format(no=no, name=r["name"], rel=r["rel"], dir=r["dir"]))
        written += 1

    new_idx = fill_auto(IDX, {"d": names_table_d(), "e": names_table_e(entries)})
    changed = False
    if new_idx is not None:
        old = open(IDX, encoding="utf-8").read()
        if new_idx != old:
            open(IDX, "w", encoding="utf-8", newline="").write(new_idx)
            changed = True

    print(f"E 新生成 {written} 篇（共 {len(entries)}），0I 表{'已刷新' if changed else '无变化'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())