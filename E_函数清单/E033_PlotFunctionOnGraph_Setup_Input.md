# E033 · PlotFunctionOnGraph_Setup_Input

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Debug/PlotFunctionOnGraph_Setup_Input`
> 目录 `Engine_MaterialFunctions01/Debug` · 8 入 1 出 · 99 个内部节点
> 菜单可见：true

## 1. 用途

Plots f(x) = y to visualize the output of another function.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `X range Y range` | Vector4 | — | X range=R-G, Y range =B-A |
| `UVs` | Vector2 | — | — |
| `Corrected Y-size` | Scalar | — | — |
| `Gradient Height` | Scalar | — | — |
| `Thickness` | Scalar | — | — |
| `Color` | Vector3 | — | — |
| `ShowGrid?` | Static_Bool | — | — |
| `f(x)` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `f(x) = y` | Unknown |

## 4. 内部构成

内部节点 99 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
