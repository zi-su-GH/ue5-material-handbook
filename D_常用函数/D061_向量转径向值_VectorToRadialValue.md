# D061 · 向量转径向值 VectorToRadialValue

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/VectorToRadialValue`
> 目录 `Engine_MaterialFunctions02/Utility` · 2 入 3 出 · 28 个内部节点
> 引擎描述：The input coordinates or vector will be transformed into radial coordinates. In the case of a vector the angle will be output in one channel and the length of the vector in the other.
> 入选依据：入度 5

---

## 1. 用途

把坐标或向量转成径向的角度与距离。做极坐标效果、雷达图。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Swizzle Coordinate Output` | Static_Bool | — | `StaticSwitch`.Value | Switch the order of the channels exported from the "radial coordinates" output. |
| `Vector or UVs` | Vector2 | — | `ComponentMask#20`、`ComponentMask#21`、`Multiply`.A 等 4 处 | Insert a vector 2 value to retrieve the vectors angle or insert uvs to retrieve radial coordinates. Note that (0,0) is not an acceptable number. |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Radial Coordinates` | `StaticSwitch` | The input coordinates or vector will be transformed into radial coordinates. In the case of a vector the angle will be output in one channel and the length of the vector in the other. |
| `Vector Converted to Angle` | `Frac` | This will return the angle of of the input vector or a radial gradient in the case of input uvs. |
| `Linear Distance` | `SquareRoot` | Returns the linear length of the input vector or a gradient of distances in the case of uvs. |

## 4. 内部结构

共 28 个节点：`ComponentMask` ×5、`FunctionOutput` ×3、`Constant` ×3、`Add` ×2、`Divide` ×2、`AppendVector` ×2、`FunctionInput` ×2、`Custom` ×1、`If` ×1、`Multiply` ×1、`SquareRoot` ×1、`StaticSwitch` ×1、`StaticBool` ×1、`TextureCoordinate` ×1、`Subtract` ×1、`Frac` ×1。

关键参数：`Constant` = 0；`Constant` = 2π；`Constant` = 1。

全部连线（上游 → 下游.引脚）：

```
`StaticSwitch` → 输出 `Radial Coordinates`
输入 `Vector or UVs` → `ComponentMask#20`
输入 `Vector or UVs` → `ComponentMask#21`
`ComponentMask#20` → `Custom`.x
`ComponentMask#21` → `Custom`.y
`Custom` → `ComponentMask#22`
`ComponentMask#22` → `Add#0`.A
常量 2π → `Add#0`.B
`Add#0` → `Divide#0`.A
常量 2π → `Divide#0`.B
`ComponentMask#22` → `Divide#2`.A
常量 2π → `Divide#2`.B
`ComponentMask#22` → `If`.A
常量 0 → `If`.B
`Divide#2` → `If`.A > B
`Divide#0` → `If`.A < B
`SquareRoot` → `AppendVector#7`.A
`Frac` → `AppendVector#7`.B
输入 `Vector or UVs` → `Multiply`.A
输入 `Vector or UVs` → `Multiply`.B
`Multiply` → `ComponentMask#23`
`Multiply` → `ComponentMask#24`
`ComponentMask#23` → `Add#1`.A
`ComponentMask#24` → `Add#1`.B
`Add#1` → `SquareRoot`
`Frac` → 输出 `Vector Converted to Angle`
`SquareRoot` → 输出 `Linear Distance`
`AppendVector#8` → `StaticSwitch`.True
`AppendVector#7` → `StaticSwitch`.False
输入 `Swizzle Coordinate Output` → `StaticSwitch`.Value
`StaticBool` → 输入 `Swizzle Coordinate Output`.Preview
`Frac` → `AppendVector#8`.A
`SquareRoot` → `AppendVector#8`.B
`Subtract` → 输入 `Vector or UVs`.Preview
`TextureCoordinate` → `Subtract`.A
常量 1 → `Subtract`.B
`Divide#2` → `Frac`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
