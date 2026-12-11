# E093 · Parallax_For_Bomb

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/Parallax_For_Bomb`
> 目录 `Engine_MaterialFunctions01/Texturing` · 14 入 7 出 · 121 个内部节点
> 菜单可见：false

## 1. 用途

Parallax Occlusion Mapping uses Ray Tracing to find the correct offsets at each point. Keep in mind that the material cost will not be easily trackable using the instruction count or shader complexity view due to the nature of the loops involved. Use the debug emissive colors to get an idea of expense based on your specified Min and Max Step sizes.

> 以上是引擎写在函数资产上的原文，实读。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Heightmap Texture` | Texture2D | — | The Texture Object containing your Heightmap |
| `Height Ratio` | Scalar | — | This is how 'deep' the heightmap is in relation to its width. Typical values are between 0.05 and 0.1. |
| `Min Steps` | Scalar | — | The Min steps is how many steps will be used when looking downward at the material. Typically fewer steps are required when looking down since there is less resulting offset. |
| `Max Steps` | Scalar | — | The Max Steps is how many steps will be performed at glancing angles where more steps are typically necessary. |
| `UVs` | Vector2 | — | The coordinates to use for mapping. Can be used with worldposition V2 values as well. |
| `Heightmap Channel` | Vector4 | — | Which Channel your heightmap texture uses. Uses Alpha channel by Default. |
| `Reference Plane` | Scalar | — | The relative point from which the parallax will be applied. When 1 or higher, all parallax will be downwards. When 0, all parallax will be upwards. |
| `Specify Manual Texture Size` | Static_Bool | — | Only used for Pixel Depth Offset. This lets you manually specify the World Size of your texture to skip some expensive instructions that are normally used to determine the UV to World Size.Defaults to False. |
| `Manual Texture Size` | Scalar | — | Only used for Pixel Depth Offset. This lets you manually specify the World Size of your texture to skip some expensive instructions that are normally used to determine the UV to World Size. |
| `Override Camera Vector` | Vector3 | — | When this pin is used, the "Use World Coordinates" option will be bypassed. This allows you to perform your own transform into an arbitrary basis for the inital camera trace. This was added mostly to add support for triplanar mapping and texture bombing. |
| `Render Shadows (Occlusion Mapping)` | Static_Bool | — | By default Shadows are disabled for performance. This allows static switching to make the Parallax Only case much cheaper. Occlusion mapping always runs 1 extra step in order to fix an artifact caused by using variable View steps with Fixed shadow steps. |
| `Light Vector` | Vector3 | — | For the occlusion pass, the light vector needs to be specified. It is suggested to use a Material Parameter Collection to define the vector using a simple level or actor blueprint. |
| `Shadow Steps` | Scalar | — | How many steps to use for the shadow occlusion pass. |
| `Shadow Penumbra` | Scalar | — | Defines how hard or soft the shadows are. The number is not in degrees since that would cost slightly more to convert to degrees. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Parallax UVs` | This returns the input UVs with Parallax Offset. |
| `Offset Only` | The offsets only from the parallax. |
| `Shadow` | This is the shadow from the specified light vector. The color is black; to colorize add a color and clamp to 1 before multiplying by your basecolor. This shadow method will be obsolete once pixel depth offset works in the main dynamic shadow pass. |
| `Pixel Depth Offset` | Pixel Depth Offset is used to give accurate intersection with other meshes as well as shadows cast by other meshes. Will cause a problem with Dynamic Shadows since the original depths will shadow the new offset depths. |
| `World Position` | World Position accounting for offset. Can be used to map virtual worldposition textures by subtracting this Z value as the vertex normal (or 0,0,1 for a floor). |
| `Tangent Light Vector` | The Light Vector Transformed into Tangent Space. Useful for custom effects using the lighting. |
| `Material Complexity - Steps Debug` | Pixel Depth Offset is used to give accurate intersection with other meshes as well as shadows cast by other meshes. Will cause a problem with Dynamic Shadows since the original depths will shadow the new offset depths. |

## 4. 内部构成

内部节点 121 个；调用了 `CameraDirectionVector`、`ParallaxOcclusionMapping`、`VectorLength`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
