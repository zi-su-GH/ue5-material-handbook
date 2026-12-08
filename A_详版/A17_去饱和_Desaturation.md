# A17 · 去饱和 Desaturation

> 路径 `/Script/Engine.MaterialExpressionDesaturation` · 分组 颜色处理 · 输出 1 个
> 一句话：把彩色往灰度拉，拉多少由 Fraction 决定。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

按比例把颜色转成灰度。

`Fraction = 0` 保持原色，`Fraction = 1` 完全灰度，中间值是「褪色」效果。做死亡状态、禁用态、老照片、环境色调统一都用它。

权重不是简单平均：引擎用的是 ITU-R BT.601 亮度权重（0.3R + 0.59G + 0.11B），所以出来的灰看起来是对的，不是发绿或发紫。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `None` | 待去饱和的颜色 |
| `Fraction` | 去饱和程度。0 = 原色，1 = 全灰 |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型 `Float3`。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

面板无可编辑属性（`Fraction` 未接时按 0 处理，即不去饱和；具体默认值未实读）。

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：死亡/失效状态。** 颜色 → `Desaturation`（Fraction 接一个参数）→ Base Color。参数从 0 拉到 1 就是「活着到灰掉」的过程。

**配法二：色调统一。** 所有贴图过一遍 `Desaturation`（Fraction 0.3–0.5），整体降低饱和度，风格化项目常用。

**配法三：做灰度遮罩。** `Fraction = 1`，输出接某个需要亮度的输入（比如自发光强度）。比 `ComponentMask` 准。

**配法四：配合 Lerp 做变色。** 去饱和后乘一个颜色，等于「先灰再上色」，做单色化效果。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**`Fraction` 是程度，不是开关。** 0.5 是半灰，很多场合想要的是 0 或 1。

**去饱和不等于调暗。** 灰色看起来比原色暗，但亮度没变（感知上变了）。要压暗用 `Multiply`。

**它不是「转灰度图」。** 输出仍是三通道，只是三通道值相同。要单通道灰度用 `ComponentMask` 取一个通道，或 `Luminance`。

**权重偏绿。** 0.59 的权重给了绿色，纯蓝和纯红去饱和后明度差别很大，这是 BT.601 的特性不是 bug。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. `Fraction` 想要的是全灰还是半灰？
2. 要单通道灰度还是三通道灰？前者用 `ComponentMask`。
3. 去饱和后颜色变暗了，是想要的吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionDesaturation` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 颜色处理 |
| 输入引脚 | `None`、`Fraction` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A15 通道掩码 ComponentMask](A15_通道掩码_Mask_ComponentMask.md)
- [A06 向量参数 VectorParameter](A06_向量参数_VectorParameter.md)

</details>

<!-- footer-index -->

---

> **编号 A17** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A16 AppendVector](A16_拼接向量_AppendVector.md) ｜ 下一篇 [A18 Time](A18_时间_Time.md)
