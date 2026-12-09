# D058 · 线性正弦 LinearSine

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/LinearSine`
> 目录 `Engine_MaterialFunctions02/Utility` · 4 入 3 出 · 34 个内部节点
> 引擎描述：A sine-like function that transitions linearly in the 0-1 range using a period of 1.
> 入选依据：入度 5

---

## 1. 用途

在 0–1 区间线性过渡、但形状接近正弦的曲线。比真 `Sine` 好控制。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Value` | Scalar | — | Insert a gradient or float value to operate on |
| `Period` | Scalar | — | Insert float value. Defaults to 1. |
| `-1 to 1` | Static_Bool | — | Constant bias scale the sine wave to a -1 to 1 range if true.  The default value is false. |
| `Sine Phase` | Static_Bool | — | Aligns phase with standard sine function. Defaults to true. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Linear Sine` | Returns 0-1 linear sine with a period of 1 |
| `Rounded Linear Sine ` | Returns 0-1 linear sine with rounded edges with a period of 1 |
| `Direction` | Returns 0 or 1 based on whether the slope of the sine wave is traveling downward (0) or upward(1). |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
