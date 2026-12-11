# D046 · 按高度混合 HeightLerp

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/HeightLerp`
> 目录 `Engine_MaterialFunctions02/Texturing` · 5 入 3 出 · 18 个内部节点
> 引擎描述：按一张高度图和过渡值，在两个值或贴图之间插值。
> 入选依据：入度 3

---

## 1. 用途

按高度图的值在两种颜色/贴图之间过渡，带过渡宽度控制。地形层混合的核心。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `A` | Vector3 | — | `LinearInterpolate`.A | 输入颜色或贴图，作为底色。 |
| `B` | Vector3 | — | `LinearInterpolate`.B | 输入颜色或贴图，随过渡相位增大逐渐显现。 |
| `Transition Phase` | Scalar | — | `Multiply`.A | 输入 0–1 的值。 |
| `Height Texture` | Scalar | — | `Subtract`.A | 输入灰度高度图，值在 0–1。 |
| `Contrast` | Scalar | — | `MaterialFunctionCall`.Contrast | 内部用廉价对比度函数，多一条指令。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Results` | Float（任意） | `LinearInterpolate` | 按高度图和过渡值在 a、b 之间插值的结果。 |
| `Alpha` | Float（任意） | `ComponentMask#22` | 插值系数。 |
| `Lerp Alpha No Contrast` | Float（任意） | `ComponentMask#3` | 插值系数。 |

## 4. 内部结构

共 18 个节点：`FunctionInput` ×5、`FunctionOutput` ×3、`Constant` ×2、`ComponentMask` ×2、`LinearInterpolate` ×1、`Subtract` ×1、`Multiply` ×1、`Add` ×1、`MaterialFunctionCall` ×1、`Clamp` ×1。

关键参数：`Constant` = 1；`Constant` = 2。

内部调用：`CheapContrast`。

全部连线（上游 → 下游.引脚）：

```
`LinearInterpolate` → 输出 `Results`
输入 `A` → `LinearInterpolate`.A
输入 `B` → `LinearInterpolate`.B
`MaterialFunctionCall` → `LinearInterpolate`.Alpha
输入 `Height Texture` → `Subtract`.A
常量 1 → `Subtract`.B
输入 `Transition Phase` → `Multiply`.A
常量 2 → `Multiply`.B
`Subtract` → `Add`.A
`Multiply` → `Add`.B
`ComponentMask#22` → 输出 `Alpha`
`MaterialFunctionCall` → `ComponentMask#22`
`Clamp` → `MaterialFunctionCall`.In
输入 `Contrast` → `MaterialFunctionCall`.Contrast
`Add` → `Clamp`
`Clamp` → `ComponentMask#3`
`ComponentMask#3` → 输出 `Lerp Alpha No Contrast`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
