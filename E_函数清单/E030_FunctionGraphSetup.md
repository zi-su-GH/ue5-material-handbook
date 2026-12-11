# E030 · FunctionGraphSetup

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Debug/FunctionGraphSetup`
> 目录 `Engine_MaterialFunctions01/Debug` · 3 入 6 出 · 35 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 3 个输入（`X range Y range`、`Gradient Height`、`UVs`），输出 6 个（`Range`、`UV`、`Corrected Y`、`Gradient Height`、`x`、`y`），内部 35 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `X range Y range` | Vector4 | — | X range=R-G, Y range =B-A |
| `Gradient Height` | Scalar | — | — |
| `UVs` | Vector2 | — | Leave this input alone unless you want to change index or know the exact effect of remapping when the input range is not 0-1. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Range` | Vector4 |
| `UV` | Float（任意） |
| `Corrected Y` | Float（任意） |
| `Gradient Height` | Float（任意） |
| `x` | Float（任意） |
| `y` | Float（任意） |

## 4. 内部构成

内部节点 35 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
