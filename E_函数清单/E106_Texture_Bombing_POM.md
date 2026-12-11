# E106 · Texture_Bombing_POM

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/Texture_Bombing_POM`
> 目录 `Engine_MaterialFunctions01/Texturing` · 9 入 1 出 · 83 个内部节点
> 菜单可见：true

## 1. 用途

Texture bombing uses multiple offset texture samples to break up tiling artifacts.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture Object` | Texture2D | — | — |
| `UVs` | Vector2 | — | — |
| `Tiling` | Scalar | — | — |
| `Offset` | Scalar | — | The strength of the random offsets. |
| `Optional Heightmap` | Texture2D | — | The heightmap input is used only when "Enable Height Lerp" is Enabled. It is used to sharpen the blend between the textures to reduce blurring that occurs with simple blended transitions. |
| `Contrast` | Scalar | — | — |
| `Enable Height Lerp` | Static_Bool | — | — |
| `Is Normalmap` | Static_Bool | — | Normal maps require a few extra instructions to account for the randomly flipping directions. Make sure to set this to TRUE when using a normal map as the input texture object. |
| `HeightRatio` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 83 个；调用了 `BreakOutFloat2Components`、`HeightLerp`、`Swizzle`、`TextureBomb_SingleSample_POM`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
