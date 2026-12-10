# D054 · 调试三通道值 DebugFloat3Values

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/DebugFloat3Values`
> 目录 `Engine_MaterialFunctions02/Utility` · 5 入 2 出 · 25 个内部节点
> 引擎描述：Plug a vector into the function and then preview the output to view the numeric values of the input vector.
> 入选依据：入度 2

---

## 1. 用途

把向量接到函数上，通过参数实时查看各分量。调试用。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Vector3` | Vector3 | — | `MaterialFunctionCall#17`.Float3 | Enter a Vector to view. |
| `MaximumNumberOfDigits` | Scalar | — | `MaterialFunctionCall#9`.MaximumNumberOfDigits、`MaterialFunctionCall#11`.MaximumNumberOfDigits、`MaterialFunctionCall#12`.MaximumNumberOfDigits | Max number of digits on either side of the decimal place. |
| `UVs` | Vector2 | — | `MaterialFunctionCall#16`.UVs | — |
| `DebugTextLocation RG_UpperRight BA_LowerLeft` | Vector4 | — | `ComponentMask#22`、`ComponentMask#23` | — |
| `Component Spacing` | Vector4 | — | `MaterialFunctionCall#9`.DebugTextLocation RG_UpperRight BA_LowerLeft、`MaterialFunctionCall#11`.DebugTextLocation RG_UpperRight BA_LowerLeft、`MaterialFunctionCall#12`.DebugTextLocation RG_UpperRight BA_LowerLeft | RG_UpperRight BA_LowerLeft |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `ColorCodedOutput` | `AppendVector#15` |
| `GreyScaleOutput` | `DotProduct` |

## 4. 内部结构

共 25 个节点：`MaterialFunctionCall` ×5、`FunctionInput` ×5、`Constant2Vector` ×3、`FunctionOutput` ×2、`ComponentMask` ×2、`Subtract` ×2、`AppendVector` ×2、`TextureCoordinate` ×1、`Multiply` ×1、`DotProduct` ×1、`Constant3Vector` ×1。

关键参数：`Constant2Vector` = (1.0, 3.0)；`Constant2Vector` = (0.0, 1.0)；`Constant2Vector` = (0.0, 2.0)；`Constant3Vector` = (1, 1, 1)。

内部调用：`BreakOutFloat3Components`、`DebugScalarValues`、`TextureCropping`。

全部连线（上游 → 下游.引脚）：

```
`AppendVector#15` → 输出 `ColorCodedOutput`
`MaterialFunctionCall#17` → `MaterialFunctionCall#9`.Number
输入 `MaximumNumberOfDigits` → `MaterialFunctionCall#9`.MaximumNumberOfDigits
`Multiply` → `MaterialFunctionCall#9`.UVs
输入 `Component Spacing` → `MaterialFunctionCall#9`.DebugTextLocation RG_UpperRight BA_LowerLeft
`MaterialFunctionCall#17` → `MaterialFunctionCall#11`.Number
输入 `MaximumNumberOfDigits` → `MaterialFunctionCall#11`.MaximumNumberOfDigits
`Subtract#18` → `MaterialFunctionCall#11`.UVs
输入 `Component Spacing` → `MaterialFunctionCall#11`.DebugTextLocation RG_UpperRight BA_LowerLeft
`MaterialFunctionCall#17` → `MaterialFunctionCall#12`.Number
输入 `MaximumNumberOfDigits` → `MaterialFunctionCall#12`.MaximumNumberOfDigits
`Subtract#20` → `MaterialFunctionCall#12`.UVs
输入 `Component Spacing` → `MaterialFunctionCall#12`.DebugTextLocation RG_UpperRight BA_LowerLeft
`TextureCoordinate` → 输入 `UVs`.Preview
输入 `UVs` → `MaterialFunctionCall#16`.UVs
`ComponentMask#22` → `MaterialFunctionCall#16`.UpperLeftCorner
`ComponentMask#23` → `MaterialFunctionCall#16`.LowerRightCorner
输入 `DebugTextLocation RG_UpperRight BA_LowerLeft` → `ComponentMask#22`
输入 `DebugTextLocation RG_UpperRight BA_LowerLeft` → `ComponentMask#23`
`MaterialFunctionCall#16` → `Multiply`.A
常量 (1.0, 3.0) → `Multiply`.B
`Multiply` → `Subtract#18`.A
常量 (0.0, 1.0) → `Subtract#18`.B
`Multiply` → `Subtract#20`.A
常量 (0.0, 2.0) → `Subtract#20`.B
输入 `Vector3` → `MaterialFunctionCall#17`.Float3
`AppendVector#15` → `DotProduct`.A
常量 (1, 1, 1) → `DotProduct`.B
`DotProduct` → 输出 `GreyScaleOutput`
`MaterialFunctionCall#9` → `AppendVector#14`.A
`MaterialFunctionCall#11` → `AppendVector#14`.B
`AppendVector#14` → `AppendVector#15`.A
`MaterialFunctionCall#12` → `AppendVector#15`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
