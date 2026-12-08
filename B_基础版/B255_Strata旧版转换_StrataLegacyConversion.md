# B255 · Strata旧版转换 StrataLegacyConversion

> 路径 `/Script/Engine.MaterialExpressionSubstrateShadingModels` · 分组 Substrate 分层着色 · 输出 1 个（无名）
> 一句话：Substrate 分层着色组，21 个输入、1 个输出。
> 数据源：类路径 / 父类 / 引脚 = 反射实读（高）；分组 = 语义归纳（中）；中文名 = 术语表机译（中）；解释与坑 = 待补。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **这是重定向别名，名字不可用。** 按 `StrataLegacyConversion` 这个名字添加会失败（MCP 报 `UNKNOWN_TYPE: Unknown node type`）；能创建出来的是 `SubstrateShadingModels`。别名只存在于反射绑定层，编辑器里显示的是 `SubstrateShadingModels` 节点。同一节点看 [B280 SubstrateShadingModels](B280_Substrate着色模型_SubstrateShadingModels.md)。

> 自动生成条目。本页只有实读的引脚与元数据，用途解释待补。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| # | 引脚 |
|---|---|
| 1 | `BaseColor` |
| 2 | `Metallic` |
| 3 | `Specular` |
| 4 | `Roughness` |
| 5 | `Anisotropy` |
| 6 | `Emissive Color` |
| 7 | `Normal` |
| 8 | `Tangent` |
| 9 | `Subsurface Color` |
| 10 | `Unused` |
| 11 | `Unused` |
| 12 | `Opacity` |
| 13 | `Thin Translucent Transmittance Color` |
| 14 | `Water Scattering Coefficients` |
| 15 | `Water Absorption Coefficients` |
| 16 | `Water Phase G` |
| 17 | `Color Scale BehindWater` |
| 18 | `Unused` |
| 19 | `Custom Tangent` |
| 20 | `Thin Translucent Surface Coverage` |
| 21 | `Single Shading Model` |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

| # | 引脚 |
|---|---|
| 1 | `（无名主引脚）` |

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

> 属性与默认值待实读。

</details>

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

> 调参经验待补。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 这个节点解决的是我当前的问题，还是「看起来该用」？
2. 它的输入引脚都接上了吗？没接的引脚会吃默认值。
3. 加完前后对一下，效果真的变了吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionSubstrateShadingModels` |
| 父类 | `MaterialExpressionSubstrateShadingModels` |
| 分组（本工程） | Substrate 分层着色 |
| 输入引脚 | `BaseColor`、`Metallic`、`Specular`、`Roughness`、`Anisotropy`、`Emissive Color`、`Normal`、`Tangent`、`Subsurface Color`、`Unused`、`Unused`、`Opacity`、`Thin Translucent Transmittance Color`、`Water Scattering Coefficients`、`Water Absorption Coefficients`、`Water Phase G`、`Color Scale BehindWater`、`Unused`、`Custom Tangent`、`Thin Translucent Surface Coverage`、`Single Shading Model` |
| 输出引脚 |  |
| 可信度 | 类路径 / 父类 / 引脚 = 高；分组 = 中；中文名 = 中（机译）；解释 = 待补 |

</details>

<!-- footer-index -->

---

<!-- auto:footer -->
> **编号 B255** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [B254 StrataHorizontalMixing](B254_Strata水平混合_StrataHorizontalMixing.md) ｜ 下一篇 [B256 StrataLightFunction](B256_Strata光照函数_StrataLightFunction.md)
<!-- /auto:footer -->

*生成于 2026-12-08 · 正文待补*
