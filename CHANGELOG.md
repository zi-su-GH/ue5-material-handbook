# CHANGELOG

按版本记录**架构级**变更：目录结构、编号体系、工具链、数据源。单篇内容修订不记在这里。

---

## v0.4 · 2026-12-08 · 面板名对照 + 快捷键表

**新增 0G 面板名与类名对照**

- 392 条，格式 `面板名_类名`（`Lerp_LinearInterpolate`），按面板名字母序排，带编号与分组。
- 显示名来源分两类：人工特例表 226 条（`gen_display_names.py` 的 `OVERRIDE`）、规则推导 166 条（类名驼峰拆词）。**不是逐项实读**，原因写在 0G 的可信度表里：`MenuCategories`/`Outputs` 是 protected，`GetCreationName()` 不是 UFUNCTION，`MaterialEditor.dll` 里 ASCII 与 UTF-16 两种编码都搜不到那张硬编码表。
- 0B 索引的「英文名」列改为「面板名_类名」，一列解决两套名字。

**新增 0H 键盘快速创建**

- 22 个键位：1–4 常量、A/D/E/I/L/M/N/O/P/R/S/T/U/V 单键、Shift+C 与 Shift+R 组合。
- 键位表来自两份互相独立的教程，完全一致；第三份中文教程的 `P=Power`/`S=Sine`/`C=Clamp` 与另两份冲突，判为错误。未逐键实测。

## v0.3 · 2026-12-08 · MCP 逐个实测

**方法**

建 `/Game/M_Verify`，用 `material.add_material_node` 的 batch 模式分 5 批把 392 个条目逐个添加，只判断存不存在。

**结果**

| 类别 | 数 | 结果 |
|---|---|---|
| 独立节点 | 337 | 全部 success |
| 重定向别名 | 54 | MCP 抽测报 `UNKNOWN_TYPE`；`load_class` 全量查 54 个均返回 None |
| 抽象类 | 1 | `GenericConstant`，创建后被置空 |

**修正了 v0.2 的一个错误结论**

v0.2 写的是「别名能用，只是重定向到目标类」。MCP 实测推翻了：`Remap`、`Burn` 按名添加直接报 `UNKNOWN_TYPE`。两种通道行为不同——Python 的 `unreal` 模块导出了 UHT 的别名转发，能拿到类对象；MCP 按类名字符串找 UClass，别名不在任何模块里。人用的是按名添加这条路，所以以 MCP 为准。

**记录的一个 MCP 怪例**

`nodeType="StaticSwitch"` 被 MCP 当成简写，实际创建的是 `StaticSwitchParameter`。MCP 有一层自己的短名映射。

**副作用**

392 个节点堆在一个材质里，编译失败（「只能有一个 Material Attribute Layers 节点」等组合冲突），与节点存在性无关。

**测试方式踩的坑（两次编辑器崩溃）**

| 时间 | 触发 | 报错 | 表现 |
|---|---|---|---|
| 15:26 | 材质里含 `GenericConstant` | `LowLevelFatalError [MaterialExpressionGenericConstant.h:15] Pure virtual not implemented` | 编辑器崩溃；那次 `add_material_node` 在客户端只看到 `-32001 Request timed out` |
| 20:49 | 重启后材质被编辑器打开编译，含未绑定输入的 `MaterialCache` | `Ensure failed: MaterialCacheDescriptor.TagOffset != 0xffffui16`（`PrimitiveSceneProxy.cpp:1288`） | 渲染线程崩溃 |

两次都出在 `/Game/M_Verify` 这个 392 节点的测试材质上。教训：验证节点存不存在，不要往一个材质里堆几百个，更不要混抽象类和依赖运行环境描述的节点；正确做法是一个节点一个材质，或者只建不编译。

**清理**

5 个临时材质用完即删（`/Game/M_Verify`、`M_ProbeTmp`、`M_AProbeTmp`、`M_BProbeTmp`、`M_Tmp2`），复查 `does_asset_exist` 全为 False。

## v0.2 · 2026-12-08 · B 系列全量生成

**规模**

- B001–B362 全部生成，全库 392 篇。A 系列 30 篇手写不变。
- B 篇内容 = 实读引脚表 + 类路径 + 父类 + 分组 + 元数据；用途解释与坑标注待补。

**数据源扩展**

- 引脚采集改用 `MaterialEditingLibrary.get_material_expression_input_names` / `..._output_names`：需要节点实例，脚本建临时材质把 362 个类一次实例化，几秒跑完。
- 新增 `_tools/data/b_series_pins.json`（362 类的引脚与路径）与 `_tools/data/aliases.json`（54 别名 + 1 抽象）。

**发现并记录的三个事实**

1. **54 个重定向别名。** 建完节点比对 `node.get_class().get_name()` 与目标类名，54 个不一致：`Strata*`→`Substrate*` 20 个、裸名→`MaterialX*` 25 个、`MaterialX*`→核心 6 个、`TerrainLayer*`→`LandscapeLayer*` 3 个。`GenericConstant` 是唯一抽象类。因此 392 个条目实际只有 337 个独立节点。
2. **68 个类不在 Engine 模块。** MaterialX 节点全在 `/Script/InterchangeImport.`，此前按 `PATH_PREFIX` 拼接路径的做法是错的，已改为一律用实读路径。
3. **分组统计被别名污染。** `composite` 组 20 条里 19 条是别名，只有 `Blend` 独立；`substrate` 组 43 条里 20 条是 Strata 别名。

**工具链**

- 新增 `_tools/gen_b_docs.py`：从 pins + aliases + 索引生成 B 篇，两遍写（正文、页脚），自动插入别名/抽象提示。
- `gen_pages.py` 的 `cn_of` 改为整词优先 + 贪心最长匹配，修掉「材质X」「薄Film」「后Process」这类拆坏的译名；术语表补 40 余条。
- 改名 82 篇（译名修正导致），同步更新 119 个文件里的链接。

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