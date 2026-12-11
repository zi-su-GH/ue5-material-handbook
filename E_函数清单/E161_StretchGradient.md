# E161 · StretchGradient

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Gradients/StretchGradient`
> 目录 `Engine_MaterialFunctions02/Gradients` · 3 入 2 出 · 20 个内部节点
> 菜单可见：true

## 1. 用途

A 0-1 uv gradient is scaled by a desired amount while retaining the uvs 0 and 1 value locations. It does this by stretching out the gradient at a point of the user's choosing.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Scale Factor` | Scalar | — |
| `Center Point` | Scalar | — |
| `0-1 Gradient` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Resulting Gradient` | Float（任意） | — |
| `Clamped area` | Float（任意） | This returns a white value for the pixels that have been stretched. |

## 4. 内部构成

内部节点 20 个；调用了 `BreakOutFloat2Components`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
