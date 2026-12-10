# D055 · 调试标量值 DebugScalarValues

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/DebugScalarValues`
> 目录 `Engine_MaterialFunctions02/Utility` · 4 入 1 出 · 127 个内部节点
> 引擎描述：Enter a value into the material function and read its return value as a number in uv space.
> 入选依据：入度 4

---

## 1. 用途

把一个标量接到函数上，用参数查看中间结果。调试用。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Number` | Scalar | — | `Abs#1`、`Reroute#6`、`Add#1`.A 等 4 处 | — |
| `MaximumNumberOfDigits` | Scalar | — | `Multiply#12`.B、`Add#13`.A、`Add#13`.B | Max number of displayed integers. |
| `UVs` | Vector2 | — | `MaterialFunctionCall#8`.UVs | — |
| `DebugTextLocation RG_UpperRight BA_LowerLeft` | Vector4 | — | `ComponentMask#12`、`ComponentMask#13` | — |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `ComponentMask#17` |

## 4. 内部结构

共 127 个节点：`Reroute` ×21、`Constant` ×15、`Multiply` ×14、`Add` ×12、`ComponentMask` ×7、`Divide` ×6、`If` ×5、`Clamp` ×5、`FunctionInput` ×4、`AppendVector` ×4、`Power` ×4、`Frac` ×4、`Ceil` ×4、`TextureSample` ×3、`Floor` ×3、`OneMinus` ×2、`Subtract` ×2、`Abs` ×2、`SphereMask` ×2、`MaterialFunctionCall` ×2、`Constant2Vector` ×2、`FunctionOutput` ×1、`LinearInterpolate` ×1、`TextureCoordinate` ×1、`Saturate` ×1。

关键参数：`Constant` = 10；`Constant` = 128.5；`Constant` = 0；`Constant` = 1；`Constant` = -0.5；`Constant2Vector` = (2.0, 0.10000000149011612)；`Constant2Vector` = (128.0, 128.0)；`Constant` = 0.5。

内部调用：`ComputeMipLevel`、`TextureCropping`。

纹理采样节点 3 个。

连线 164 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
