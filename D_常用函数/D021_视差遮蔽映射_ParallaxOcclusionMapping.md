# D021 · 视差遮蔽映射 ParallaxOcclusionMapping

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ParallaxOcclusionMapping`
> 目录 `Engine_MaterialFunctions01/Texturing` · 15 入 7 出 · 127 个内部节点
> 引擎描述：Parallax Occlusion Mapping uses Ray Tracing to find the correct offsets at each point. Keep in mind that the material cost will not be easily trackable using the instruction count or shader complexity view due to the nature of the loops involved. Use the debug emissive colors to get an idea of expense based on your specified Min and Max Step sizes.
> 入选依据：入度 3

---

## 1. 用途

射线步进伪造真实凹凸与自阴影，127 个节点。引擎警告其开销不能用指令数估算。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Heightmap Texture` | Texture2D | — | The Texture Object containing your Heightmap |
| `Height Ratio` | Scalar | — | This is how 'deep' the heightmap is in relation to its width. Typical values are between 0.05 and 0.1. |
| `Min Steps` | Scalar | — | The Min steps is how many steps will be used when looking downward at the material. Typically fewer steps are required when looking down since there is less resulting offset. |
| `Max Steps` | Scalar | — | The Max Steps is how many steps will be performed at glancing angles where more steps are typically necessary. |
| `UVs` | Vector2 | — | The coordinates to use for mapping. Can be used with worldposition V2 values as well. |
| `Heightmap Channel` | Vector4 | — | Which Channel your heightmap texture uses. Uses Alpha channel by Default. |
| `Reference Plane` | Scalar | — | The relative point from which the parallax will be applied. When 1 or higher, all parallax will be downwards. When 0, all parallax will be upwards. |
| `Use World Coordinates` | Static_Bool | — | If using world coordinates as the UVs, the shader needs to skip the tangent->world transform. This saves a few instructions. Default = FALSE |
| `Specify Manual Texture Size` | Static_Bool | — | Only used for Pixel Depth Offset. This lets you manually specify the World Size of your texture to skip some expensive instructions that are normally used to determine the UV to World Size.Defaults to False. |
| `Manual Texture Size` | Scalar | — | Only used for Pixel Depth Offset. This lets you manually specify the World Size of your texture to skip some expensive instructions that are normally used to determine the UV to World Size. |
| `Render Shadows (Occlusion Mapping)` | Static_Bool | — | By default Shadows are disabled for performance. This allows static switching to make the Parallax Only case much cheaper. Occlusion mapping always runs 1 extra step in order to fix an artifact caused by using variable View steps with Fixed shadow steps. |
| `Light Vector` | Vector3 | — | For the occlusion pass, the light vector needs to be specified. It is suggested to use a Material Parameter Collection to define the vector using a simple level or actor blueprint. |
| `Shadow Steps` | Scalar | — | How many steps to use for the shadow occlusion pass. |
| `Shadow Penumbra` | Scalar | — | Defines how hard or soft the shadows are. The number is not in degrees since that would cost slightly more to convert to degrees. |
| `Transform To VertexNormal` | Static_Bool | — | — |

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

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
