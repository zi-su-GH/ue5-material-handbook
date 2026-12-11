# E314 · TextureVariation

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Texturing/TextureVariation`
> 目录 `Engine_MaterialFunctions03/Texturing` · 9 入 5 出 · 119 个内部节点
> 菜单可见：true

## 1. 用途

Gives Texture UV variation that can be used to break up tiling of repetitive textures. It is designed to use displacement maps to create an intersection based on height, and then does a temporal dither. This avoids needing to pass in every texture to be randomized as a texture object and instead the "Shifted UVs" output can be used for regular texture samples. Make sure to set texture samples to MipValueMode: Derivative. Additional Parameters such as Dithering and Scale Variance can be adjusted by creating a material instance of this material.

> 以上是引擎写在函数资产上的原文，实读。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Heightmap` | Texture2D | — | This should contain a Texture Object with a Displacement map. Make sure to specify the Height Channel to match your texture. |
| `UVs` | Vector2 | — | The base input UVs |
| `Variation Scale` | Scalar | — | This is how large the variation pattern should be relative to the base texture. |
| `Variation Levels` | Scalar | — | This inputs allows you to change how many random variation bands there are. |
| `Heightmap Influence` | Scalar | — | How much the displacement affects the blend edge location. |
| `Mask Channel` | Vector4 | — | Which channel to use |
| `Random Rotation and Scale` | Static_Bool | — | Whether to randomly rotate the texture samples. When enabled, this can cause issues with anisotropic Mip Maps. If this causes issues, consider using the function "Compute Mip Level" as an alternative to DDX,DDY. |
| `Use Dither` | Static_Bool | — | Enabling Dither uses a pattern to alternate between layers in a way that Temporal Anti Aliasing can smooth out. |
| `HQ Edge Comparison` | Static_Bool | — | Reads a second displacement sample so that at cell boundaries, both heights will be used when making a height comparison for a more accurate intersection. When false, only one displacement value is used. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Shifted UVs` | The randomly shifted UVs. Plug this pin into your texture UVs. |
| `Raw UVs` | To fix mip map artifacts, set your texture samples to MipValueMode: Derivative and use DDX, DDY from this Raw UVs pin. This will ensure the mip maps are calculated from clean unmodified UVs. |
| `DDX` | — |
| `Random Offset` | This is the random UV offset given to each random sample. The B channel contains the raondom Rotation used to fix up Normals. |
| `DDY` | — |

## 4. 内部构成

内部节点 119 个；调用了 `DitherTemporalAA`、`TextureVariation_RotateUV`、`WorldPosition-XY`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
