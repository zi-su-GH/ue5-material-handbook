# D046 · 按高度混合 HeightLerp

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/HeightLerp`
> 目录 `Engine_MaterialFunctions02/Texturing` · 5 入 3 出 · 18 个内部节点
> 引擎描述：Lerp between two values or textures based off of a height map and a transition value.
> 入选依据：入度 3

---

## 1. 用途

按高度图的值在两种颜色/贴图之间过渡，带过渡宽度控制。地形层混合的核心。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `A` | Vector3 | — | `LinearInterpolate`.A | Enter a color or texture. This texture Acts as the base. |
| `B` | Vector3 | — | `LinearInterpolate`.B | Enter a color or texture. This texture is exposed as the Transistion Phase increases. |
| `Transition Phase` | Scalar | — | `Multiply`.A | Enter a value between 0-1. |
| `Height Texture` | Scalar | — | `Subtract`.A | Enter a grayscale heightmap with values between 0-1. |
| `Contrast` | Scalar | — | `MaterialFunctionCall`.Contrast | Uses cheap contrast function and adds one instruction. |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Results` | `LinearInterpolate` | Lerped result of value a and b based off of the input heightmap and transition value. |
| `Alpha` | `ComponentMask#22` | Value used in lerp function. |
| `Lerp Alpha No Contrast` | `ComponentMask#3` | Value used in lerp function. |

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
