# CHANGELOG

按版本记录**架构级**变更：目录结构、编号体系、工具链、数据源。单篇内容修订不记在这里。

---

## v0.1 · 2026-12-08 · 初步建立

**工程骨架**

- 目录对标 `../Niagara`：`00_总纲/` `A_详版/` `B_基础版/` `C_参数/` `_tools/`。
- 总纲 7 篇：主清单（来源声明 + 分级）、分组总览、全量索引、引脚类型、材质属性与着色模型、可用域与显隐、模板规范。
- 参数手册 2 篇：材质属性参数、节点参数。

**数据源**

- 采集方式：编辑器 Python 反射遍历 `unreal` 模块全部 `MaterialExpression*` 类，共 414 个。
- 每个类取：类名、类路径、父类链（`__mro__`）。属性与菜单分类用 MCP `inspect_class` 抽取（`MenuCategories`、`Outputs` 为 protected，Python 侧读不到）。
- 原始数据落 `_tools/data/expression_catalog.json`，分组定稿落 `_tools/data/buckets.json`。
- 引擎版本 `5.8.4-58902052+++UE5+Release-5.8`。

**编号体系**

- 414 类 = 392 可添加节点 + 21 内部基类 + 1 根类。
- A01–A30 详版（手写），B001–B362 基础版（生成）。编号一次分配，后续新增追加到 B 末尾。
- 分组 22 组，按功能语义归纳，**非引擎菜单原文**（理由见 00 §1）。

**工具链**

- `gen_pages.py`：从 `buckets.json` 重写 0A 各组成员表、0B 全表与统计、`materials_index.json/.csv`。只重写 `<!-- auto:xxx -->` 标记段，正文不动。
- `validate.py`：内链、footer 锚点、文件名空格、索引与文件双向一致。
- `refold.py`：按标题层级重排 `<details>`，默认展开「1. 用途」「2. 引脚与属性」。
- Niagara 的 `build_index.py` 不适配（它解析 Niagara 的路径/阶段字段），未带过来。

**内容**

- A 详版 4 篇：Constant3Vector、TextureSample、LinearInterpolate、Fresnel。引脚与属性全部 MCP 实读。
- B 基础版 3 篇：Constant、Blend、Reroute。验证生成格式。
- 待建 385 篇，编号已占位，0B 状态列标明。

**已知限制**

- 分组归属为中可信：`MenuCategories` 是 protected 属性，全量 392 个节点逐个走 MCP 代价过大，改为语义归纳。抽查 4 个节点：`Constant3Vector`（引擎 Constants + Vectors / 本工程 const）、`TextureSample`（Texture / texture）、`LinearInterpolate`（Math + Utility / math）三项一致；`Fresnel` 引擎归 Utility，本工程按用途归入光照与阴影，属已知偏差。
- B 系列中文名为术语表机译，未经人工校对。
- 材质节点无官方 Description（414 个类的 `Desc` 实测全空），所以本工程没有「官方说明原文」层，这是与 Niagara 手册的结构性差异，不是遗漏。