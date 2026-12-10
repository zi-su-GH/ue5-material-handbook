# D002 · 二维方框遮罩 BoxMask-2D

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/BoxMask-2D`
> 目录 `Engine_MaterialFunctions01/Gradient` · 4 入 1 出 · 15 个内部节点
> 引擎描述：Draws a box in 2D Space. Controls for size and falloff.
> 入选依据：目录 Gradient 全收

---

## 1. 用途

在 UV 空间画一个可调大小与羽化的矩形。做方形光斑、界面高亮框、方形渐变。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `A` | Vector2 | — | `Subtract#4`.A | The Position Coordinates to measure the box. Default is World Position and can be left default in most cases. |
| `B` | Vector2 | — | `Subtract#4`.B | The Center Point location of the box |
| `Bounds` | Vector2 | — | `Multiply`.A | The bounds of the cube in X Y Z. |
| `Edge Falloff` | Scalar | — | `Divide`.B | Falloff of the edge gradient in units. |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `OneMinus` |

## 4. 内部结构

共 15 个节点：`FunctionInput` ×4、`Subtract` ×2、`FunctionOutput` ×1、`Max` ×1、`MaterialFunctionCall` ×1、`Clamp` ×1、`Abs` ×1、`Divide` ×1、`OneMinus` ×1、`WorldPosition` ×1、`Multiply` ×1。

内部调用：`VectorLength`。

全部连线（上游 → 下游.引脚）：

```
`OneMinus` → 输出 `Result`
`Abs` → `Subtract#3`.A
`Multiply` → `Subtract#3`.B
`Subtract#3` → `Max`.A
`Max` → `MaterialFunctionCall`.Vector 2
`Divide` → `Clamp`
`Subtract#4` → `Abs`
`MaterialFunctionCall` → `Divide`.A
输入 `Edge Falloff` → `Divide`.B
`Clamp` → `OneMinus`
`WorldPosition` → 输入 `A`.Preview
输入 `Bounds` → `Multiply`.A
输入 `A` → `Subtract#4`.A
输入 `B` → `Subtract#4`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
