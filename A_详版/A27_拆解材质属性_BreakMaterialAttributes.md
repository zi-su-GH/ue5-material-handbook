# A27 · 拆解材质属性 BreakMaterialAttributes

> 路径 `/Script/Engine/MaterialExpressionBreakMaterialAttributes` · 分组 材质属性 · 输出 27 个引脚（BaseColor / Metallic / Specular / Roughness / Anisotropy / EmissiveColor / Opacity / OpacityMask / Normal / Tangent / WorldPositionOffset / SubsurfaceColor / ClearCoat / ClearCoatRoughness / AmbientOcclusion / Refraction / CustomizedUV0 / CustomizedUV1 / CustomizedUV2 / CustomizedUV3 / CustomizedUV4 / CustomizedUV5 / CustomizedUV6 / CustomizedUV7 / PixelDepthOffset / ShadingModel / Displacement）
> 一句话：把属性结构拆回一个个引脚，每个引脚都能单独接出去。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

把属性结构拆成一个个独立引脚。

和 `MakeMaterialAttributes` 正好相反。用途是「只想改其中一个属性」：拆开，取需要的那个，改完再拼回去（配合 `MakeMaterialAttributes` 或 `SetMaterialAttributes`）。

27 个输出引脚与 Make 的输入一一对应，名称略有差别：Make 的是 `CustomizedUVs_0`，Break 的是 `CustomizedUV0`（实读差异）。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `属性` | 待拆的 `MaterialAttributes` 结构。**引脚显示名就是「属性」**（本机实读） |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

| 引脚 | 说明 |
|---|---|
| `BaseColor` | 基础色 |
| `Metallic` | 金属度 |
| `Specular` | 高光 |
| `Roughness` | 粗糙度 |
| `Anisotropy` | 各向异性 |
| `EmissiveColor` | 自发光 |
| `Opacity` | 不透明度 |
| `OpacityMask` | 不透明遮罩 |
| `Normal` | 法线 |
| `Tangent` | 切线 |
| `WorldPositionOffset` | 顶点位移 |
| `SubsurfaceColor` | 次表面色 |
| `ClearCoat` | 清漆 |
| `ClearCoatRoughness` | 清漆粗糙度 |
| `AmbientOcclusion` | 环境光遮蔽 |
| `Refraction` | 折射 |
| `CustomizedUV0` | 自定义 UV0 |
| `CustomizedUV1` | 自定义 UV1 |
| `CustomizedUV2` | 自定义 UV2 |
| `CustomizedUV3` | 自定义 UV3 |
| `CustomizedUV4` | 自定义 UV4 |
| `CustomizedUV5` | 自定义 UV5 |
| `CustomizedUV6` | 自定义 UV6 |
| `CustomizedUV7` | 自定义 UV7 |
| `PixelDepthOffset` | 像素深度偏移 |
| `ShadingModel` | 着色模型 |
| `Displacement` | 位移 |

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

无面板可编辑属性。

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：局部改属性。** 上游属性结构 → 拆开 → 只改 Roughness → 再打包。其余属性原样传下去。

**配法二：读某个属性做判断。** 拆开取 `Opacity`，按它决定别处的逻辑。

**配法三：混合后再拆。** `BlendMaterialAttributes` 的结果拆开，单独提取某一项做二次处理。

**配法四：调试。** 拆开把所有输出接一个 `Custom` 打印，检查结构里到底有什么。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**输入引脚叫「属性」，不是 `MaterialAttributes`。** 本机编辑器实读的显示名就是中文两个字。在英文界面下可能是 `Material Attributes`，找的时候注意。

**拆开再打包会丢掉未连接的属性。** 拆出来的引脚如果不接回 Make，那个属性就没了（变成默认值）。改一个属性要接回全部。

**两级节点来回拆包有编译开销。** 拆了又拼、拼了又拆，编译器会生成中间结构。能只在末端拆一次就别拆两次。

**输出引脚名和 Make 的输入名不完全一致。** `CustomizedUV0` vs `CustomizedUVs_0`，接错会得到空值。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 拆开后没接回去的属性，知道会变默认值吗？
2. 只为一个属性就拆包，值得吗？
3. 自定义 UV 的引脚名对上了吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine/MaterialExpressionBreakMaterialAttributes` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 材质属性 |
| 输入引脚 | `属性` |
| 输出引脚 | `BaseColor`、`Metallic`、`Specular`、`Roughness`、`Anisotropy`、`EmissiveColor`、`Opacity`、`OpacityMask`、`Normal`、`Tangent`、`WorldPositionOffset`、`SubsurfaceColor`、`ClearCoat`、`ClearCoatRoughness`、`AmbientOcclusion`、`Refraction`、`CustomizedUV0`、`CustomizedUV1`、`CustomizedUV2`、`CustomizedUV3`、`CustomizedUV4`、`CustomizedUV5`、`CustomizedUV6`、`CustomizedUV7`、`PixelDepthOffset`、`ShadingModel`、`Displacement` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A26 打包材质属性 MakeMaterialAttributes](A26_打包材质属性_MakeMaterialAttributes.md)

</details>

<!-- footer-index -->

---

> **编号 A27** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A26 MakeMaterialAttributes](A26_打包材质属性_MakeMaterialAttributes.md) ｜ 下一篇 [A28 SceneDepth](A28_场景深度_SceneDepth.md)
