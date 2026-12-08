#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 _tools/data/buckets.json 生成：0A 各组成员表、0B 全量索引、materials_index.json/.csv。

设计：
  - 0A/0B 的正文由人写，脚本只重写 `<!-- auto:xxx -->` 与 `<!-- /auto:xxx -->` 之间的表格段。
  - 编号分配：A01-A30 取 buckets.json 的 a_series 顺序；其余按分组顺序、组内字母序编 B001 起。
  - 状态：A_详版/ 或 B_基础版/ 下存在 `<编号>_*.md` 即为「已建」。
  - 中文名：A 系列人工给；B 系列由术语表拼译，未命中词保留英文（标「机译」）。

用法:
  python _tools/gen_pages.py            # 重写表格段与索引
  python _tools/gen_pages.py --check    # 只比对，不写；有差异退出码 1
"""
import csv
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "_tools", "data")
OV = os.path.join(ROOT, "00_总纲", "0A_节点分组总览.md")
IDX = os.path.join(ROOT, "00_总纲", "0B_单节点全量索引.md")
SUBDIRS = ("A_详版", "B_基础版")
PATH_PREFIX = "/Script/Engine.MaterialExpression"

# 术语表：B 系列中文名由这些词拼装（机译，中可信）
TERMS = {
    # 常量与参数
    "Constant": "常量", "Constants": "常量", "Double": "双精度", "Generic": "通用",
    "Static": "静态", "Bool": "布尔", "Shading": "着色", "Model": "模型", "Models": "模型",
    "Data": "数据", "Driven": "驱动", "Shader": "着色器", "Platform": "平台", "Info": "信息",
    "Scalar": "标量", "Vector": "向量", "Parameter": "参数", "Parameters": "参数",
    "Channel": "通道", "Mask": "掩码", "Dynamic": "动态", "Collection": "集合",
    "Transform": "变换", "Curve": "曲线", "Atlas": "图集", "Row": "行",
    "Font": "字体", "Sample": "采样",
    # 数学
    "Add": "加法", "Subtract": "减法", "Multiply": "乘法", "Divide": "除法",
    "Min": "最小值", "Max": "最大值", "Abs": "绝对值", "Power": "幂", "Square": "平方",
    "Root": "根", "Logarithm": "对数", "Exponential": "指数", "Frac": "小数部分",
    "Floor": "向下取整", "Ceil": "向上取整", "Round": "四舍五入", "Truncate": "截断",
    "Sign": "符号", "Modulo": "取模", "Fmod": "浮点取模", "Step": "阶跃",
    "Smooth": "平滑", "Saturate": "饱和", "Clamp": "限幅", "Length": "长度",
    "Distance": "距离", "Dot": "点", "Product": "积", "Cross": "叉", "Normalize": "归一化",
    "One": "一", "Minus": "减", "Linear": "线性", "Interpolate": "插值",
    "Inverse": "反向", "Remap": "重映射", "Sphere": "球形", "Delta": "增量",
    "Time": "时间", "Derive": "推导", "Normal": "法线", "Float": "浮点", "UInt": "无符号整数",
    "To": "转", "Spherical": "球形", "Particle": "粒子", "Opacity": "不透明度",
    # 三角与噪声
    "Sine": "正弦", "Cosine": "余弦", "Tangent": "正切", "Arc": "反", "Sine2": "正弦",
    "Fast": "快速", "Noise": "噪声", "Blue": "蓝", "Sobol": "索伯尔序列",
    "Temporal": "时域", "White": "白",
    # 向量与合成
    "Append": "拼接", "Component": "分量", "Swizzle": "通道重排", "Rotate": "旋转",
    "About": "绕", "Axis": "轴", "Rotator": "旋转器",
    "Blend": "混合", "Burn": "灼烧", "Dodge": "减淡", "Difference": "差值",
    "Disjoint": "分离", "Over": "覆盖", "Overlay": "叠加", "Plus": "加亮",
    "Screen": "滤色", "Matte": "遮片", "Premult": "预乘", "Unpremult": "去预乘",
    "Contrast": "对比度", "Place": "放置", "Split": "拆分", "Left": "左", "Right": "右",
    "Top": "上", "Bottom": "下", "Ramp": "渐变", "Range": "范围",
    # 纹理
    "Texture": "纹理", "Object": "对象", "Property": "属性", "Coordinate": "坐标",
    "Coordinates": "坐标", "Antialiased": "抗锯齿", "Record": "记录", "Streaming": "流送",
    "Sprite": "精灵", "Panner": "平移器", "Bump": "凹凸", "Offset": "偏移",
    "Cube": "立方", "Volume": "体积", "Array": "数组", "Sub": "子", "UV": "UV",
    "Blur": "模糊",
    # 坐标与空间
    "World": "世界", "Position": "位置", "Local": "局部", "Actor": "Actor",
    "Camera": "相机", "Reflection": "反射", "Light": "光照", "Vertex": "顶点",
    "Pixel": "像素", "Color": "颜色", "Orientation": "朝向", "Radius": "半径",
    "Bounds": "包围盒", "Pre": "预", "Skinned": "蒙皮", "View": "视图", "Size": "尺寸",
    "Map": "映射", "AR": "AR", "Passthrough": "透传", "Two": "双", "Sided": "面",
    "Tangent": "切线", "WS": "世界空间",
    # 颜色
    "Desaturation": "去饱和", "Luminance": "亮度", "Hsv": "HSV", "Rgb": "RGB",
    "Black": "黑", "Body": "体", "Hair": "毛发", "Atmospheric": "大气", "Fog": "雾",
    "SRGB": "sRGB", "Working": "工作", "Space": "空间",
    # 场景与深度
    "Scene": "场景", "Depth": "深度", "Without": "无", "Water": "水", "Texel": "纹素",
    "Fade": "淡出", "Of": "的", "Field": "场", "DBuffer": "DBuffer",
    "Nearest": "最近", "Surface": "表面", "Gradient": "梯度", "Approx": "近似",
    "AO": "AO", "Fields": "场", "Rendering": "渲染", "Switch": "开关", "Signed": "有符号",
    "User": "用户", "Path": "路径", "Tracing": "追踪", "Buffer": "缓冲",
    "Quality": "质量", "Ray": "射线", "Type": "类型",
    # 光照
    "Fresnel": "菲涅尔", "Lightmass": "光照贴图", "Replace": "替换", "Shadow": "阴影",
    "GI": "全局光照", "Precomputed": "预计算", "Eye": "眼睛", "Adaptation": "适应",
    "Lightmap": "光照贴图", "UVs": "UV", "Main": "主", "Directional": "平行光",
    "Capture": "捕捉", "Pass": "通道",
    # 大气与体积
    "Sky": "天空", "Atmosphere": "大气", "Aerial": "空中", "Perspective": "透视",
    "Distant": "远处", "Scattered": "散射", "Disk": "圆盘", "Illuminance": "照度",
    "Ground": "地面", "Env": "环境", "Advanced": "高级", "Material": "材质",
    "Input": "输入", "Output": "输出", "Cloud": "云", "Empty": "空", "Skipping": "跳过",
    "Sparse": "稀疏",
    # 粒子
    "Direction": "方向", "Macro": "宏", "Motion": "运动", "Relative": "相对",
    "Random": "随机", "Rotation": "旋转", "Decal": "贴花", "Lifetime": "生命周期",
    "Mipmap": "Mipmap", "Level": "级别", "Per": "每", "Instance": "实例",
    "Custom": "自定义", "Amount": "量", "Interpolator": "插值器", "Attributes": "属性",
    # 材质属性
    "Make": "构建", "Break": "拆解", "Get": "获取", "Set": "设置",
    "Attributes": "属性", "Legacy": "旧版", "Layer": "层", "Stack": "栈",
    # 流程
    "If": "条件", "Then": "则", "Else": "否则", "Feature": "特性",
    "ShadingPath": "着色路径", "Stage": "阶段", "Required": "必需", "Samplers": "采样器",
    "Previous": "上一帧", "Frame": "帧", "Bindless": "无绑定", "Nanite": "Nanite",
    "First": "第一", "Person": "人称", "Orthographic": "正交", "Post": "后",
    "Flag": "标记", "Test": "测试",
    # 输出
    "Bent": "弯折", "Clear": "清漆", "Coat": "层", "Thin": "薄", "Translucent": "透明",
    "Single": "单", "Absorption": "吸收", "Medium": "介质", "MotionVector": "运动矢量",
    "Responsiveness": "响应度", "Virtual": "虚拟", "Runtime": "运行时",
    "Grass": "草地", "Physical": "物理", "Neural": "神经", "Network": "网络",
    "Function": "函数",
    # 地形
    "Landscape": "地形", "Terrain": "地形", "Visibility": "可见性", "Weight": "权重",
    "SpeedTree": "SpeedTree",
    # 虚拟纹理
    "VirtualTexture": "虚拟纹理", "Mesh": "网格", "Paint": "绘制", "Feature": "特性",
    # 物理场
    "Eval": "求值", "Physics": "物理", "Integer": "整数", "SamplePhysics": "物理场采样",
    # 工具
    "Comment": "注释", "Reroute": "重路由", "Named": "命名", "Declaration": "声明",
    "Usage": "使用", "Proxy": "代理", "Cache": "缓存", "MaterialX": "MaterialX",
    # 专有名词与漏译（整体保留或固定译名）
    "MaterialX": "MaterialX", "Strata": "Strata", "Substrate": "Substrate",
    "BSDF": "BSDF", "F0": "F0", "DDX": "DDX", "DDY": "DDY", "LWC": "LWC",
    "UInt": "无符号整数", "Sampler": "采样器", "BiasScale": "偏移缩放",
    "Arccosine": "反余弦", "Arcsine": "反正弦", "Arctangent": "反正切",
    "PostProcess": "后处理", "Layering": "分层", "Properties": "属性",
    "Attribute": "属性", "AttributeLayers": "属性层", "Derivative": "导数",
    "Coords": "坐标", "Cull": "剔除", "Speed": "速度", "From": "来自",
    "Is": "是否为", "On": "在", "Index": "索引", "Fractal": "分形",
    "Subsurface": "次表面", "Volumetric": "体积", "Film": "薄膜",
    "UI": "界面", "HSL": "HSL", "Equation": "方程", "Noise": "噪声",
    # Substrate
    "Strata": "Strata", "Substrate": "Substrate", "BSDF": "BSDF", "Slab": "平板",
    "Unlit": "无光照", "UI": "UI", "Select": "选择", "Toon": "卡通", "ThinFilm": "薄膜",
    "Haziness": "雾度", "Secondary": "次级", "Roughness": "粗糙度",
    "Metalness": "金属度", "Diffuse": "漫反射", "Albedo": "反照率", "F0": "F0",
    "Transmittance": "透射率", "MFP": "平均自由程", "Horizontal": "水平",
    "Vertical": "垂直", "Mixing": "混合", "Simple": "简单", "Convert": "转换",
    "Decal": "贴花", "LightFunction": "光照函数", "PostProcess": "后处理",
    "CloudBSDF": "云BSDF", "LegacyConversion": "旧版转换", "Utility": "工具",
    "Base": "基类", "Select": "选择", "ShadingModels": "着色模型",
}


def split_words(name):
    """TextureSampleParameter2D -> ['Texture','Sample','Parameter','2D']"""
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", name)
    s = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", " ", s)
    s = re.sub(r"(?<=[a-zA-Z])(?=\d)", " ", s)
    return s.split()


def cn_of(name):
    """先整词查表，再按词贪心最长匹配拼接；未命中保留英文。"""
    if name in TERMS:
        return TERMS[name]
    words = split_words(name)
    out, i = [], 0
    while i < len(words):
        for j in range(min(4, len(words) - i), 0, -1):
            cand = "".join(words[i:i + j])
            if cand in TERMS:
                out.append(TERMS[cand])
                i += j
                break
        else:
            out.append(words[i])
            i += 1
    return "".join(out) or name


def de_camel(name):
    return " ".join(split_words(name))


def built_numbers():
    """返回已建编号集合，如 {'A01','A02','B001'}（A 补两位、B 补三位）"""
    have = set()
    for d in SUBDIRS:
        p = os.path.join(ROOT, d)
        if not os.path.isdir(p):
            continue
        for f in os.listdir(p):
            m = re.match(r"^([AB])(\d{2,3})_", f)
            if m and f.endswith(".md"):
                n = int(m.group(2))
                have.add(f"A{n:02d}" if m.group(1) == "A" else f"B{n:03d}")
    return have


def build():
    data = json.load(open(os.path.join(DATA, "buckets.json"), encoding="utf-8"))
    cat = json.load(open(os.path.join(DATA, "expression_catalog.json"), encoding="utf-8"))
    real_path = {r["cls"]: r["path"] for r in cat}
    disp_path = os.path.join(DATA, "display_names.json")
    disp = json.load(open(disp_path, encoding="utf-8")) if os.path.exists(disp_path) else {}
    groups = data["groups"]
    a_series = data["a_series"]
    have = built_numbers()

    a_names = {x["name"] for x in a_series}
    entries = []
    # A 系列
    for i, x in enumerate(a_series, 1):
        entries.append({
            "no": f"A{i:02d}", "cn": x["cn"], "en": x["name"],
            "path": real_path.get("MaterialExpression" + x["name"], PATH_PREFIX + x["name"]), "group": x["group"],
            "detail": "详版", "built": f"A{i:02d}" in have,
            "display": disp.get(x["name"], x["name"]),
        })
    # B 系列：跳过 A 已占用的
    n = 0
    for g in groups:
        for m in g["members"]:
            if m in a_names:
                continue
            n += 1
            entries.append({
                "no": f"B{n:03d}", "cn": cn_of(m), "en": m,
                "path": real_path.get("MaterialExpression" + m, PATH_PREFIX + m), "group": g["key"],
                "detail": "基础版", "built": f"B{n:03d}" in have,
                "display": disp.get(m, m),
            })
    return data, entries


def table_for_group(entries, key, gname):
    rows = [e for e in entries if e["group"] == key]
    out = [f"| 编号 | 节点 | 中文名（机译） | 状态 |", "|---|---|---|---|"]
    for e in rows:
        st = "已建" if e["built"] else "待建"
        out.append(f"| {e['no']} | {e['en']} | {e['cn']} | {st} |")
    return "\n".join(out)


def fill_auto(path, mapping):
    """替换文件里 <!-- auto:key --> ... <!-- /auto:key --> 之间的内容"""
    if not os.path.exists(path):
        return None
    text = open(path, encoding="utf-8").read()
    for key, body in mapping.items():
        pat = re.compile(rf"(<!-- auto:{key} -->\n)(.*?)(<!-- /auto:{key} -->)", re.S)
        if not pat.search(text):
            print(f"  [WARN] 未找到标记 auto:{key} in {os.path.basename(path)}")
            continue
        text = pat.sub(lambda m: m.group(1) + body + "\n" + m.group(3), text)
    return text


def index_table(entries):
    out = ["| 编号 | 中文名 | 面板名_类名 | 类路径 | 分组 | 详细度 | 状态 |", "|---|---|---|---|---|---|---|"]
    for e in entries:
        st = "已建" if e["built"] else "待建"
        out.append(f"| {e['no']} | {e['cn']} | {e['display']}_{e['en']} | `{e['path']}` | {e['group']} | {e['detail']} | {st} |")
    return "\n".join(out)


def names_table(entries):
    rows = sorted(entries, key=lambda e: (e["display"].lower(), e["en"]))
    out = ["| 面板名_类名 | 编号 | 中文名 | 分组 | 详细度 |", "|---|---|---|---|---|"]
    for e in rows:
        out.append(f"| `{e['display']}_{e['en']}` | {e['no']} | {e['cn']} | {e['group']} | {e['detail']} |")
    return "\n".join(out)


def stats_table(entries):
    a = [e for e in entries if e["detail"] == "详版"]
    b = [e for e in entries if e["detail"] == "基础版"]
    ab = sum(1 for e in a if e["built"])
    bb = sum(1 for e in b if e["built"])
    out = ["| 项 | 总数 | 已建 | 待建 |", "|---|---|---|---|",
           f"| A 详版 | {len(a)} | {ab} | {len(a) - ab} |",
           f"| B 基础版 | {len(b)} | {bb} | {len(b) - bb} |",
           f"| 合计 | {len(entries)} | {ab + bb} | {len(entries) - ab - bb} |"]
    return "\n".join(out)


def main():
    check = "--check" in sys.argv
    data, entries = build()
    gmap = {g["key"]: g["name"] for g in data["groups"]}

    # 0A：每组一张表
    mapping = {}
    for g in data["groups"]:
        mapping[g["key"]] = table_for_group(entries, g["key"], g["name"])

    changed = []
    new_ov = fill_auto(OV, mapping)
    if new_ov is not None:
        old = open(OV, encoding="utf-8").read()
        if new_ov != old:
            changed.append("00_总纲/0A_节点分组总览.md")
            if not check:
                open(OV, "w", encoding="utf-8", newline="").write(new_ov)

    # 0B：全表
    new_idx = fill_auto(IDX, {"index": index_table(entries), "stats": stats_table(entries)})
    if new_idx is not None:
        old = open(IDX, encoding="utf-8").read()
        if new_idx != old:
            changed.append("00_总纲/0B_单节点全量索引.md")
            if not check:
                open(IDX, "w", encoding="utf-8", newline="").write(new_idx)

    # 0G 对照表
    gp = os.path.join(ROOT, "00_总纲", "0G_面板名与类名对照.md")
    new_g = fill_auto(gp, {"names": names_table(entries)})
    if new_g is not None:
        old = open(gp, encoding="utf-8").read()
        if new_g != old:
            changed.append("00_总纲/0G_面板名与类名对照.md")
            if not check:
                open(gp, "w", encoding="utf-8", newline="").write(new_g)

    # materials_index
    payload = {
        "engine": data.get("engine"),
        "generated": "2026-12-08",
        "total": len(entries),
        "built": sum(1 for e in entries if e["built"]),
        "fields": ["no", "cn", "en", "path", "group", "detail", "built"],
        "items": [
            {"no": e["no"], "cn": e["cn"], "en": e["en"], "path": e["path"],
             "group": e["group"], "groupName": gmap.get(e["group"], ""),
             "detail": e["detail"], "built": e["built"]}
            for e in entries
        ],
    }
    jp = os.path.join(ROOT, "materials_index.json")
    cp = os.path.join(ROOT, "materials_index.csv")
    old_json = json.dumps(payload, ensure_ascii=False, indent=1)
    if check:
        cur = open(jp, encoding="utf-8").read() if os.path.exists(jp) else ""
        if cur != old_json + "\n":
            changed.append("materials_index.json")
        print(("DIFF " if changed else "SAME ") + ", ".join(changed) if changed else "SAME 全部一致")
        return 1 if changed else 0

    with open(jp, "w", encoding="utf-8", newline="") as f:
        f.write(old_json + "\n")
    with open(cp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["编号", "中文名", "英文名", "类路径", "分组", "分组中文", "详细度", "状态"])
        for e in entries:
            w.writerow([e["no"], e["cn"], e["en"], e["path"], e["group"],
                        gmap.get(e["group"], ""), e["detail"], "已建" if e["built"] else "待建"])

    print(f"条目 {len(entries)}（已建 {payload['built']}）")
    for c in changed:
        print("  重写", c)
    print("写出 materials_index.json / .csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())