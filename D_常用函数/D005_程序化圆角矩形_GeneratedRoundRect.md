# D005 · 程序化圆角矩形 GeneratedRoundRect

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/GeneratedRoundRect`
> 目录 `Engine_MaterialFunctions01/Gradient` · 5 入 1 出 · 20 个内部节点
> 引擎描述：在二维空间画一个方框，尺寸和羽化可调。
> 入选依据：目录 Gradient 全收

---

## 1. 用途

在 UV 空间画一个带圆角的矩形，尺寸与圆角可调。UI 图标底板、圆角高亮框。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `UV Coords` | Vector2 | — | `Subtract#4`.A | 量方框用的位置坐标。默认世界坐标，多数情况不用改。 |
| `Box Dimensions` | Vector2 | — | `Subtract#0`.A | 方框的宽和高。 |
| `CornerRadius` | Scalar | — | `Divide`.B、`Subtract#0`.B | 边缘渐变的羽化宽度，单位是距离。 |
| `Center` | Vector2 | — | `Subtract#4`.B | 方框的中心点位置。 |
| `Sharpness` | Scalar | — | `Add`.A | 方框的中心点位置。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `Result` | Float（任意） | `Saturate` |

## 4. 内部结构

共 20 个节点：`FunctionInput` ×5、`Subtract` ×3、`Multiply` ×2、`FunctionOutput` ×1、`Max` ×1、`MaterialFunctionCall` ×1、`Clamp` ×1、`Abs` ×1、`Divide` ×1、`OneMinus` ×1、`TextureCoordinate` ×1、`Saturate` ×1、`Add` ×1。

内部调用：`VectorLength`。

全部连线（上游 → 下游.引脚）：

```
`Saturate` → 输出 `Result`
`Abs` → `Subtract#3`.A
`Multiply#3` → `Subtract#3`.B
`Subtract#3` → `Max`.A
`Max` → `MaterialFunctionCall`.Vector 2
`Divide` → `Clamp`
`Subtract#4` → `Abs`
`MaterialFunctionCall` → `Divide`.A
输入 `CornerRadius` → `Divide`.B
`Clamp` → `OneMinus`
`TextureCoordinate` → 输入 `UV Coords`.Preview
`Subtract#0` → `Multiply#3`.A
输入 `UV Coords` → `Subtract#4`.A
输入 `Center` → `Subtract#4`.B
输入 `Box Dimensions` → `Subtract#0`.A
输入 `CornerRadius` → `Subtract#0`.B
`OneMinus` → `Multiply#4`.A
`Add` → `Multiply#4`.B
`Multiply#4` → `Saturate`
输入 `Sharpness` → `Add`.A
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
