# A14 · 一减 OneMinus

> 路径 `/Script/Engine.MaterialExpressionOneMinus` · 分组 算术与数学 · 输出 1 个
> 一句话：算 1 减去输入，用来把遮罩反过来。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

输出 `1 − 输入`。

只有一个用途：反相。遮罩反过来（白变黑）、菲涅尔反过来（边缘透明变中心透明）、距离衰减反过来（近处亮变远处亮）。

三通道输入时是逐通道反相，不是整体亮度反转。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `None` | 待反相的值。引脚显示名为 `None` |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型跟随输入。输入三通道就输出三通道。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

无面板可编辑属性。就是 `1 − 输入`。

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：遮罩反相。** 一张遮罩的 `R` 接进来，输出就是它的反面。做「只在遮罩外」的效果。

**配法二：菲涅尔内外翻转。** `Fresnel` → `OneMinus` → Opacity。正对透明、边缘实心，做玻璃球。

**配法三：深度淡出反向。** `DepthFade` 的输出反相，做近处浓、远处淡。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**输入超过 1 时输出是负数。** 1 − 1.5 = −0.5，接进颜色会被截到 0（黑），接进粗糙度会出问题。前面加 `Saturate`。

**它不是「整体变暗」。** 0.2 变 0.8，是变亮不是变暗。想要变暗用 `Multiply` 或 `Power`。

**三通道是逐通道反相。** 红色 (1,0,0) 变成 (0,1,1) 青色，这是补色，不是灰。做「颜色反转」时效果可能不是想要的。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 输入值域在 0–1 吗？超出会出负数。
2. 要的是反相还是变暗？变暗用乘法。
3. 三通道反相得到的是补色，这是想要的吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionOneMinus` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 算术与数学 |
| 输入引脚 | `None` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A13 限幅 Clamp](A13_限幅_Clamp.md)
- [A04 菲涅尔 Fresnel](A04_菲涅尔_Fresnel.md)

</details>

<!-- footer-index -->

---

> **编号 A14** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A13 Clamp](A13_限幅_Clamp.md) ｜ 下一篇 [A15 ComponentMask](A15_通道掩码_Mask_ComponentMask.md)
