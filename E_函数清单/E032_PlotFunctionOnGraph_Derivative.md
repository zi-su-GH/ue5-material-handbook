# E032 · PlotFunctionOnGraph_Derivative

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Debug/PlotFunctionOnGraph_Derivative`
> 目录 `Engine_MaterialFunctions01/Debug` · 7 入 4 出 · 142 个内部节点
> 菜单可见：true

## 1. 用途

Plots f(x) = y to visualize the output of another function. This version includes the derivative which requires running the function twice, once with  x + Δx as the input.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `X range Y range` | Vector4 | — | X range=R-G, Y range =B-A |
| `Gradient Height` | Scalar | — | — |
| `Thickness` | Scalar | — | — |
| `ShowGrid?` | Static_Bool | — | — |
| `Color` | Vector3 | — | — |
| `f(x)` | Scalar | — | — |
| `f(x + Δx)` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `f(x) = y` | Float（任意） |
| `d(x)` | Float（任意） |
| `x` | Float（任意） |
| `x + Δx` | Float（任意） |

## 4. 内部构成

内部节点 142 个；调用了 `AlphaOffset`、`CameraDepthFade`、`DebugScalarValues`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
