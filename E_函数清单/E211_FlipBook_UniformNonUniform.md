# E211 · FlipBook_UniformNonUniform

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/FlipBook_UniformNonUniform`
> 目录 `Engine_MaterialFunctions02/Texturing` · 7 入 5 出 · 44 个内部节点
> 菜单可见：false

## 1. 用途

This is a special version of the flipbook function only useful to the RenderToTexture blueprint. It allows you to sample Non-Uniform flipbooks from within Uniform Textures. Ie, like a letterboxed flipbook which is how all RenderTarget Previews are set up.

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture` | Texture2D | — | — |
| `Animation  Phase (0-1)` | Scalar | — | Apply a "frac" material node to the input value if time is used to control the animation phase. |
| `Number of Columns` | Scalar | — | Enter the number of images horizontally across the texture. |
| `Number of Rows` | Scalar | — | Enter the number of images vertically across the texture. |
| `UVs` | Vector2 | — | Insert the texture coordinate of your choice. |
| `Clamp Anim (see tooltip)` | Static_Bool | — | A frac operation is applied to the animation phase. This causes a value of exactly 1 in the animation phase input to return 0. Enabling this feature will clamp the animation phase value from 0 to .9999 which avoids the issue. |
| `MipBias` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Vector3 |
| `UVs` | Float（任意） |
| `Y Row` | Float（任意） |
| `Alpha` | Float（任意） |
| `Blend Phase` | Float（任意） |

## 4. 内部构成

内部节点 44 个；调用了 `Round`、`ScaleUVsByCenter`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
