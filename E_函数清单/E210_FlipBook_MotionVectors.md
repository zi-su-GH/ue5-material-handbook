# E210 · FlipBook_MotionVectors

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/FlipBook_MotionVectors`
> 目录 `Engine_MaterialFunctions02/Texturing` · 12 入 6 出 · 98 个内部节点
> 菜单可见：true

## 1. 用途

Flipbook with additional options for Motion Vectors. Animates a texture in a flipbook like fashion.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Animation  Phase (0-1)` | Scalar | — | Apply a "frac" material node to the input value if time is used to control the animation phase. |
| `Number of Columns X` | Scalar | — | Enter the number of images horizontally across the texture. |
| `Number of Rows Y` | Scalar | — | Enter the number of images vertically across the texture. |
| `Texture` | Texture2D | — | — |
| `UVs` | Vector2 | — | Insert the texture coordinate of your choice. |
| `Motion Vector Texture` | Texture2D | — | This texture should be linear and in the 0-1 color space. Internally it is bias-scaled into the -1 to 1 range. |
| `Phase to Debug` | Scalar | — | If 0, Debug is Disable. If 1, Debug Forward Motion Vectors. If 2, debug Reverse Motion vectors. |
| `Motion Vector Intensity` | Scalar | — | This texture should be linear and in the 0-1 color space. Internally it is bias-scaled into the -1 to 1 range. |
| `Double Apply Motion Vectors` | Static_Bool | — | This option is more expensive but higher quality. It uses a double dependent texture read (a texture fed into UVs twice) in order to 'update' the motion vectors so they can maintain their velocities through frame transition more accurately. |
| `Use Custom UVs` | Static_Bool | — | — |
| `Custom UV Input` | Vector2 | — | — |
| `Custom UV2 Input` | Vector2 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |
| `Alpha` | Float（任意） |
| `Blend Phase` | Float（任意） |
| `Forward Motion Vectors` | Float（任意） |
| `CustomUV Output` | Float（任意） |
| `CustomUV2 Output` | Float（任意） |

## 4. 内部构成

内部节点 98 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
