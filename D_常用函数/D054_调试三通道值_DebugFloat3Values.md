# D054 · 调试三通道值 DebugFloat3Values

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/DebugFloat3Values`
> 目录 `Engine_MaterialFunctions02/Utility` · 5 入 2 出 · 25 个内部节点
> 引擎描述：Plug a vector into the function and then preview the output to view the numeric values of the input vector.
> 入选依据：入度 2

---

## 1. 用途

把向量接到函数上，通过参数实时查看各分量。调试用。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Vector3` | Vector3 | — | Enter a Vector to view. |
| `MaximumNumberOfDigits` | Scalar | — | Max number of digits on either side of the decimal place. |
| `UVs` | Vector2 | — | — |
| `DebugTextLocation RG_UpperRight BA_LowerLeft` | Vector4 | — | — |
| `Component Spacing` | Vector4 | — | RG_UpperRight BA_LowerLeft |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `ColorCodedOutput` | — |
| `GreyScaleOutput` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
