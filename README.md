# UE5 材质表达式手册

UE 5.8.4 材质编辑器里 **每一个可添加节点** 一篇文档：它是什么、在哪个分组、引脚怎么接、坑在哪。

对标同目录下的 `../Niagara`（Niagara 模块手册），但有一处结构性差异必须先说清楚：

> **材质节点是 C++ 类，不是资产。** Niagara 模块带官方 Description 字段，能原文收录；材质表达式没有——414 个类的 `Desc` 属性实测 **全部为空**。所以这套手册的「官方说明」层不存在，能实读的是类名、资源路径、菜单分类、引脚与属性默认值。凡是解释性内容，一律标为经验判断。

## 从哪开始

| 你要做的事 | 打开 |
|---|---|
| 按编号找某个节点 | [0B_单节点全量索引.md](00_总纲/0B_单节点全量索引.md)（392 条全覆盖） |
| 面板上看到的名字对不上类名 | [0G_面板名与类名对照.md](00_总纲/0G_面板名与类名对照.md)（`Lerp_LinearInterpolate` 这种格式，392 条） |
| 想用快捷键建节点 | [0H_键盘快速创建.md](00_总纲/0H_键盘快速创建.md)（按住键 + 左键，22 个键位） |
| 找 `WorldAlignedTexture` 这类函数 | [0I_材质函数索引.md](00_总纲/0I_材质函数索引.md)（D 85 · E 390，按调用热度筛） |
| 看某功能组有哪些节点 | [0A_节点分组总览.md](00_总纲/0A_节点分组总览.md)（22 组） |
| 判断这库靠不靠谱 | [00_材质_清单.md](00_总纲/00_材质_清单.md) 顶部「来源声明」 |
| 引脚类型怎么转 | [0C_引脚类型与数据流.md](00_总纲/0C_引脚类型与数据流.md) |
| 混合模式 / 着色模型 / 域 有哪些取值 | [0D_材质属性与着色模型.md](00_总纲/0D_材质属性与着色模型.md) |
| 节点为什么是灰的、引脚为什么不出现 | [0E_节点可用域与显隐规律.md](00_总纲/0E_节点可用域与显隐规律.md) |
| 想按这套格式写自己的 | [0F_模板规范.md](00_总纲/0F_模板规范.md) |
| 参数先学哪些、怎么调 | [C01_材质属性参数.md](C_参数/C01_材质属性参数.md) + [C02_节点参数.md](C_参数/C02_节点参数.md) |

## 两种详细度

- **详版（A 系列）**：手写。引脚逐个说、常用配法、坑、自检 3 问。属性名与默认值经 MCP（C++ 反射 `inspect_class`）实读。
- **基础版（B 系列）**：按类名与反射数据生成。类路径 + 分组 + 引脚名 + 可编辑属性 + 自检问句；没有手写调参的地方统一标「生成条目，调参待补」——这是说清楚「这格是空的」，不是遗漏。

现状：**392 篇全部建成**。A 系列 30 篇手写（引脚、属性、配法、坑都在）；B 系列 362 篇的内容核心是实读引脚表，用途解释大多标着「待补」——两档厚薄不同，0B 的详细度列能区分。

**392 里有 54 个名字不可用**：`StrataSlabBSDF`、`Overlay`、`Remap` 这类是重定向别名，按名添加会报 `UNKNOWN_TYPE`，能建出来的是 `SubstrateSlabBSDF`、`MaterialXOverlay`、`MaterialXRemap`。这类条目的 §1 第一行会说明并链到目标篇，全表在 00 的 §5，实测记录在 §5.4。

## 数据从哪来

枚举编辑器 Python 环境里 `unreal` 模块的全部 `MaterialExpression*` 类（414 个），逐个：

- 类路径 → 反射实读。多数是 `/Script/Engine.MaterialExpressionXxx`，但 **68 个不在 Engine 模块**：MaterialX 节点在 `/Script/InterchangeImport.`，另有个别在其它模块。路径一律用实读值，不按前缀拼
- 父类链 → `__mro__` 实读
- 菜单分类 `MenuCategories` → 该属性是 protected，Python 读不到，**只有 MCP `inspect_class` 能读**；本工程的分组是按类名语义归纳的，不是引擎菜单原文，见 00 的分级表
- 引脚名 → `MaterialEditingLibrary.get_material_expression_input_names` / `..._output_names`，需要一个节点实例才能调，所以批量脚本会先建个临时材质把 362 个类都实例化一遍
- 重定向别名 → 建完节点比对 `node.get_class().get_name()` 与目标类名，不一致的就是别名
- 可编辑属性与默认值 → MCP `inspect_class` 的 `defaultProperties`

引擎版本 `5.8.4-58902052+++UE5+Release-5.8`。

**材质函数不在本手册范围。** 像 `RadialGradientExponential`、`LinearGradient` 这类是 Material Function（资产，在 `/Engine/Functions/` 下），不是 `MaterialExpression` 类，反射枚举扫不到。引擎自带 575 个（去重后，604 个文件），数量比表达式还多。本手册只管「右键菜单里能加的单节点」，函数是另一套东西，需要时单独查引擎目录。

## 别全信

分级表在 `00` 顶部。一句话：**类名、路径、父类、枚举取值是高可信（实读）；分组归属是中（语义归纳）；节点解释、配法、坑是中低（经验判断）。**

## 机器可读

- `_tools/data/expression_catalog.json` — 414 个类的原始反射数据（类名 / 父类 / 路径）
- `_tools/data/buckets.json` — 分组定稿与 A 系列名单
- `materials_index.json` / `materials_index.csv` — 392 条的结构化索引：编号、中英名、类路径、分组、详细度、文件名、状态

## 自己跑

需要 Python 3.8+，无第三方依赖。

```bash
python _tools/gen_pages.py       # 重写 0A/0B 表格 + materials_index.json/.csv
python _tools/validate.py        # 内链 / 编号缺口 / footer 锚点 / 文件名空格
python _tools/refold.py          # 按标题层级重排折叠块（幂等）
```

脚本只读工程内文件，不连引擎。引擎数据已固化在 `_tools/data/`。

## 许可

文档内容（所有 `.md`）© 2026 zi-su-GH，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)。`_tools/` 下的脚本采用 MIT，见 [LICENSE-MIT](LICENSE-MIT)。

文档里的类名、路径、枚举取值来自 Unreal Engine，版权归 Epic Games；本项目只记录这些事实并给出解释与经验判断，与 Epic 无隶属关系。

## 目录

```
README.md                      入口（本文件）
LICENSE / LICENSE-MIT          文档 CC BY 4.0 / 脚本 MIT
CHANGELOG.md                   架构级变更记录
materials_index.json           机器可读索引
materials_index.csv
00_总纲/
  00_材质_清单.md              主清单 + 来源声明 + 可信度分级
  0A_节点分组总览.md            按功能组查
  0B_单节点全量索引.md          按编号查
  0C_引脚类型与数据流.md
  0D_材质属性与着色模型.md
  0E_节点可用域与显隐规律.md
  0F_模板规范.md
  0G_面板名与类名对照.md        面板名_类名 对照，392 条
  0H_键盘快速创建.md            按住键 + 左键建节点，22 个键位
  0I_材质函数索引.md            材质函数索引（D 85 / E 390），不在 392 条内
C_参数/
  C01_材质属性参数.md
  C02_节点参数.md
A_详版/                        A01–A30（全 30 篇）
B_基础版/                      B001–B362（全 362 篇）
D_常用函数/                    D001–D085（引脚去向 + 内部结构图，含入选依据）
E_函数清单/                    E001–E390（引擎描述 + 引脚 + 内部构成，缺 E314）
_tools/                        gen_pages / validate / refold
  data/                        反射原始数据 + 分组定稿
```

---

*共 392 个可添加节点 · 覆盖 UE 5.8.4 · 建立 2026-12-08*