# A26 · 打包材质属性 MakeMaterialAttributes

> 路径 `/Script/Engine.MaterialExpressionMakeMaterialAttributes` · 分组 材质属性 · 输出 1 个
> 一句话：把二十多个表面输入打成一个属性结构，用一根线传下去。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

把一整套表面属性打包成一个结构体值。

用途是把「材质长什么样」这件事变成一个可以传递、混合、拆解的值。分层材质、地形混合、材质函数之间传参都靠它。

27 个输入引脚是 UE 5.8 的完整集合，绝大多数场合只接五六个。没接的引脚按默认值走。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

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
| `CustomizedUVs_0` | 自定义 UV0 |
| `CustomizedUVs_1` | 自定义 UV1 |
| `CustomizedUVs_2` | 自定义 UV2 |
| `CustomizedUVs_3` | 自定义 UV3 |
| `CustomizedUVs_4` | 自定义 UV4 |
| `CustomizedUVs_5` | 自定义 UV5 |
| `CustomizedUVs_6` | 自定义 UV6 |
| `CustomizedUVs_7` | 自定义 UV7 |
| `PixelDepthOffset` | 像素深度偏移 |
| `ShadingModel` | 着色模型 |
| `Displacement` | 位移（细分） |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型 `MaterialAttributes`——粗线，能一次传一整套表面属性。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

无面板可编辑属性。所有可调项都是输入引脚。

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：打包给分层材质。** 把一层的完整属性打成一个结构，交给 `BlendMaterialAttributes` 与另一层混合。

**配法二：材质函数输出。** 材质函数的输出类型设成 `MaterialAttributes`，一次返回整套表面。比拆成十个输出引脚干净。

**配法三：接材质的属性输出。** 打包后直接接主材质的 `Material Attributes` 引脚（需在材质设置里启用使用材质属性）。

**配法四：只打包变化的部分。** 配合 `SetMaterialAttributes` 只覆盖某几个属性，其余沿用上游。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**多数引脚空着就是默认值，不是「不生效」。** 比如 Metallic 不接按 0、Roughness 不接按 0.5。整套属性被覆盖，上游的值不会自动透传。

**`CustomizedUVs_*` 不是普通 UV。** 那是「自定义 UV 通道」，需要材质设置里开对应数量的自定义 UV 才有意义。

**结构体走线占据的编译资源比单值多。** 一张图里到处传属性结构，编译时间和指令数都会上升。非必要不用。

**`Displacement` 只在开启细分的材质上有意义。** 没开细分接了也不起作用。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 需要的属性都接了吗？没接的会走默认值。
2. 这里真的需要属性结构吗？直接连单值更省。
3. 材质设置里开了「使用材质属性」吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionMakeMaterialAttributes` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 材质属性 |
| 输入引脚 | `BaseColor`、`Metallic`、`Specular`、`Roughness`、`Anisotropy`、`EmissiveColor`、`Opacity`、`OpacityMask`、`Normal`、`Tangent`、`WorldPositionOffset`、`SubsurfaceColor`、`ClearCoat`、`ClearCoatRoughness`、`AmbientOcclusion`、`Refraction`、`CustomizedUVs_0`、`CustomizedUVs_1`、`CustomizedUVs_2`、`CustomizedUVs_3`、`CustomizedUVs_4`、`CustomizedUVs_5`、`CustomizedUVs_6`、`CustomizedUVs_7`、`PixelDepthOffset`、`ShadingModel`、`Displacement` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A27 拆解材质属性 BreakMaterialAttributes](A27_拆解材质属性_BreakMaterialAttributes.md)

</details>

<!-- footer-index -->

---

> **编号 A26** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A25 Comment](A25_注释_Comment.md) ｜ 下一篇 [A27 BreakMaterialAttributes](A27_拆解材质属性_BreakMaterialAttributes.md)
