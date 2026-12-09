#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""材质手册结构校验。

校验项:
  1. links    所有 md 内部链接的目标文件存在（链接目标按 URL 解码后比对）
  2. footer   每篇单节点文档含 <!-- footer-index --> 锚点
  3. names    文件名不含空格
  4. index    索引与文件的对应关系：
              - 文件存在 → 必须有索引条目（否则是漏登记）
              - 索引「待建」→ 允许没有文件（这是正常的占位状态）
              - 索引「已建」→ 必须有文件（否则状态是假的）
  5. dup      编号重复

用法:
  python _tools/validate.py          只检查，输出 PASS/FAIL
  python _tools/validate.py --fix    先自动修可修项（文件名空格），再检查

退出码: 0 全 PASS, 1 有 FAIL
"""
import json
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUBDIRS = ("00_总纲", "A_详版", "B_基础版", "C_参数", "D_常用函数", "E_函数清单")
FOOTER_ANCHOR = "<!-- footer-index -->"
INDEX_JSON = os.path.join(ROOT, "materials_index.json")

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
DOC_RE = re.compile(r"^([AB])(\d{2,3})_")


def md_files():
    out = [f for f in sorted(os.listdir(ROOT)) if f.endswith(".md")]
    for d in SUBDIRS:
        p = os.path.join(ROOT, d)
        if os.path.isdir(p):
            out += [f"{d}/{f}" for f in sorted(os.listdir(p)) if f.endswith(".md")]
    return out


def doc_files(files):
    return [f for f in files if DOC_RE.match(os.path.basename(f))]


def check_links(files):
    errs = []
    total = 0
    for f in files:
        text = open(os.path.join(ROOT, f), encoding="utf-8").read()
        base = os.path.dirname(os.path.join(ROOT, f))
        for m in LINK_RE.finditer(text):
            dest = m.group(1).strip()
            if dest.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = urllib.parse.unquote(dest.split("#")[0])
            if not target:
                continue
            total += 1
            if not os.path.exists(os.path.normpath(os.path.join(base, target))):
                line = text[: m.start()].count("\n") + 1
                errs.append(f"{f}:{line} 链接失效 -> {target}")
    return total, errs


def check_footer(files):
    errs = []
    for f in doc_files(files):
        text = open(os.path.join(ROOT, f), encoding="utf-8").read()
        if FOOTER_ANCHOR not in text:
            errs.append(f"{f} 缺少 {FOOTER_ANCHOR} 锚点")
    return errs


def check_names(files):
    return [f for f in files if " " in os.path.basename(f)]


def number_of(fname):
    m = DOC_RE.match(os.path.basename(fname))
    return (m.group(1), int(m.group(2))) if m else None


def check_index(files):
    """索引 ↔ 文件双向一致。"""
    errs = []
    if not os.path.exists(INDEX_JSON):
        return ["materials_index.json 不存在，先跑 _tools/gen_pages.py"]
    data = json.load(open(INDEX_JSON, encoding="utf-8"))
    by_no = {i["no"]: i for i in data["items"]}

    on_disk = {}
    for f in doc_files(files):
        no = number_of(f)
        key = f"A{no[1]:02d}" if no[0] == "A" else f"B{no[1]:03d}"
        if key in on_disk:
            errs.append(f"编号重复：{key} 同时出现在 {on_disk[key]} 与 {f}")
        on_disk[key] = f

    for key, f in on_disk.items():
        if key not in by_no:
            errs.append(f"{f} 有文件但索引里没有 {key}（漏登记）")
        elif not by_no[key]["built"]:
            errs.append(f"{f} 存在但索引标的是「待建」，跑 gen_pages.py 刷新状态")

    for key, item in by_no.items():
        if item["built"] and key not in on_disk:
            errs.append(f"索引标「已建」但找不到 {key} 的文件")
    return errs


def autofix(files):
    fixed = []
    for f in list(files):
        name = os.path.basename(f)
        if " " not in name:
            continue
        d = os.path.dirname(f)
        new = name.replace(" ", "_")
        src = os.path.join(ROOT, f)
        dst = os.path.join(ROOT, d, new)
        if os.path.exists(dst):
            continue
        os.rename(src, dst)
        old_refs = {name, name.replace(" ", "%20")}
        for g in md_files():
            p = os.path.join(ROOT, g)
            t = open(p, encoding="utf-8").read()
            o = t
            for old in old_refs:
                t = t.replace("(" + old + ")", "(" + new + ")")
            if t != o:
                open(p, "w", encoding="utf-8", newline="").write(t)
        fixed.append(f"{f} -> {os.path.join(d, new)}")
    return fixed


def main():
    fix = "--fix" in sys.argv
    if fix:
        for item in autofix(md_files()):
            print(f"[FIX] {item}")
    files = md_files()
    total, link_errs = check_links(files)
    foot_errs = check_footer(files)
    name_errs = check_names(files)
    idx_errs = check_index(files)

    def report(title, errs, detail=""):
        if errs:
            print(f"FAIL  {title}  ({len(errs)} 项){detail}")
            for e in errs[:40]:
                print("      -", e)
            if len(errs) > 40:
                print(f"      ... 另有 {len(errs) - 40} 项")
            return False
        print(f"PASS  {title}{detail}")
        return True

    print(f"根目录: {ROOT}")
    print(f"单节点文档: {len(doc_files(files))} 篇，md 总数 {len(files)}，内部链接 {total} 条\n")
    ok = True
    ok &= report("内部链接完整", link_errs)
    ok &= report("footer-index 锚点", foot_errs)
    ok &= report("文件名无空格", name_errs)
    ok &= report("索引与文件一致", idx_errs)
    print("\n结果:", "ALL PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())