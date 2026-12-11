# D058 · 线性正弦 LinearSine

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/LinearSine`
> 目录 `Engine_MaterialFunctions02/Utility` · 4 入 3 出 · 34 个内部节点
> 引擎描述：A sine-like function that transitions linearly in the 0-1 range using a period of 1.
> 入选依据：入度 5

---

## 1. 用途

在 0–1 区间线性过渡、但形状接近正弦的曲线。比真 `Sine` 好控制。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Value` | Scalar | — | `Add`.A、`StaticSwitch#1`.False | Insert a gradient or float value to operate on |
| `Period` | Scalar | — | `Divide`.B、`Multiply#0`.B | Insert float value. Defaults to 1. |
| `-1 to 1` | Static_Bool | — | `StaticSwitch#0`.Value、`StaticSwitch#2`.Value | Constant bias scale the sine wave to a -1 to 1 range if true.  The default value is false. |
| `Sine Phase` | Static_Bool | — | `StaticSwitch#1`.Value | Aligns phase with standard sine function. Defaults to true. |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Linear Sine` | `StaticSwitch#0` | Returns 0-1 linear sine with a period of 1 |
| `Rounded Linear Sine ` | `StaticSwitch#2` | Returns 0-1 linear sine with rounded edges with a period of 1 |
| `Direction` | `LinearInterpolate#2` | Returns 0 or 1 based on whether the slope of the sine wave is traveling downward (0) or upward(1). |

## 4. 内部结构

共 34 个节点：`Constant` ×6、`Multiply` ×6、`FunctionInput` ×4、`FunctionOutput` ×3、`StaticSwitch` ×3、`LinearInterpolate` ×2、`ConstantBiasScale` ×2、`StaticBool` ×2、`Frac` ×1、`OneMinus` ×1、`Floor` ×1、`Subtract` ×1、`Divide` ×1、`Add` ×1。

关键参数：`Constant` = 2 ×2；`Constant` = 3；`Constant` = 0.5；`Constant` = 1；`Constant` = 0.25。

连线 42 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
