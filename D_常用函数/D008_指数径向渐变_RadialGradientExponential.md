# D008 · 指数径向渐变 RadialGradientExponential

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/RadialGradientExponential`
> 目录 `Engine_MaterialFunctions01/Gradient` · 5 入 1 出 · 24 个内部节点
> 引擎描述：Creates a radial gradient using the input UV coordinates and applies exponential density with specified density.
> 入选依据：目录 Gradient 全收

---

## 1. 用途

从中心往外衰减的圆形渐变，`Density` 控制衰减曲线。默认值 2.333 让边缘偏硬。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `UVs` | Vector2 | — | `Distance`.A、`Divide#0`.A | Position in UV space |
| `CenterPosition` | Vector2 | — | `Distance`.B | Position in UV space |
| `Radius` | Scalar | — | `Multiply#29`.A、`Multiply#29`.B、`Divide#0`.B 等 4 处 | Radius in fraction of UV Space |
| `Density` | Scalar | — | `MaterialFunctionCall#37`.Density、`MaterialFunctionCall#38`.Density | — |
| `Invert Density` | Static_Bool | — | `StaticSwitch`.Value | — |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `RadialGradientExponential` | `StaticSwitch` |

## 4. 内部结构

共 24 个节点：`FunctionInput` ×5、`OneMinus` ×3、`Multiply` ×3、`Divide` ×3、`MaterialFunctionCall` ×2、`FunctionOutput` ×1、`TextureCoordinate` ×1、`Distance` ×1、`Subtract` ×1、`SquareRoot` ×1、`Clamp` ×1、`StaticSwitch` ×1、`StaticBool` ×1。

内部调用：`ExponentialDensity`。

全部连线（上游 → 下游.引脚）：

```
`StaticSwitch` → 输出 `RadialGradientExponential`
`Divide#1` → `MaterialFunctionCall#37`.Depth
输入 `Density` → `MaterialFunctionCall#37`.Density
`TextureCoordinate` → 输入 `UVs`.Preview
`MaterialFunctionCall#37` → `OneMinus#4`
输入 `UVs` → `Distance`.A
输入 `CenterPosition` → `Distance`.B
`Distance` → `Multiply#28`.A
输入 `Radius` → `Multiply#29`.A
输入 `Radius` → `Multiply#29`.B
`Multiply#28` → `Multiply#30`.A
`Multiply#28` → `Multiply#30`.B
`Multiply#29` → `Subtract`.A
`Multiply#30` → `Subtract`.B
`Subtract` → `SquareRoot`
输入 `UVs` → `Divide#0`.A
输入 `Radius` → `Divide#0`.B
`Multiply#28` → `Divide#1`.A
输入 `Radius` → `Divide#1`.B
`Divide#1` → `OneMinus#0`
`OneMinus#0` → `Clamp`
`OneMinus#0` → `MaterialFunctionCall#38`.Depth
输入 `Density` → `MaterialFunctionCall#38`.Density
`MaterialFunctionCall#37` → `StaticSwitch`.True
`OneMinus#5` → `StaticSwitch`.False
输入 `Invert Density` → `StaticSwitch`.Value
`MaterialFunctionCall#38` → `OneMinus#5`
`StaticBool` → 输入 `Invert Density`.Preview
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
