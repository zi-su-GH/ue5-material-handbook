# E209 · FlipBook

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/FlipBook`
> 目录 `Engine_MaterialFunctions02/Texturing` · 8 入 4 出 · 38 个内部节点
> 菜单可见：true

## 1. 用途

Animates a texture in a flipbook like fashion.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture` | Texture2D | — | — |
| `Animation  Phase (0-1)` | Scalar | — | Apply a "frac" material node to the input value if time is used to control the animation phase. |
| `Number of Columns` | Scalar | — | Enter the number of images horizontally across the texture. |
| `Number of Rows` | Scalar | — | Enter the number of images vertically across the texture. |
| `UVs` | Vector2 | — | Insert the texture coordinate of your choice. |
| `MipBias/Level` | Scalar | — | — |
| `Clamp Anim (see tooltip)` | Static_Bool | — | A frac operation is applied to the animation phase. This causes a value of exactly 1 in the animation phase input to return 0. Enabling this feature will clamp the animation phase value from 0 to .9999 which avoids the issue. |
| `Use Mip Bias (T) Level (F)` | Static_Bool | — | Defaults to true. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Result` | Unknown | — |
| `UVs` | Float（任意） | — |
| `Alpha` | Unknown | — |
| `UV Center` | Float（任意） | This value can be used for subsquent rotaiton operatons etc. |

## 4. 内部构成

内部节点 38 个；调用了 `DebugFloat2Values`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
