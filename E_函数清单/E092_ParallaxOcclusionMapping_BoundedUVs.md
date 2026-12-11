# E092 · ParallaxOcclusionMapping_BoundedUVs

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ParallaxOcclusionMapping_BoundedUVs`
> 目录 `Engine_MaterialFunctions01/Texturing` · 13 入 6 出 · 147 个内部节点
> 菜单可见：true

## 1. 用途

Parallax Occlusion Mapping uses Ray Tracing to find the correct offsets at each point. Keep in mind that the material cost will not be easily trackable using the instruction count or shader complexity view due to the nature of the loops involved. Use the debug emissive colors to get an idea of expense based on your specified Min and Max Step sizes. This version allows inputting a Bounded UV range and will ignore samples outside and provide a mask for when the trace leaves the bounded region.

> 以上是引擎写在函数资产上的原文，实读。

这个函数在材质函数菜单里可以直接拖出。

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
| `Use World Coordinates` | Static_Bool | — | If using world coordinates as the UVs, the shader needs to skip the tangent->world transform. This saves a few instructions. Default = FALSE |
| `Specify Manual Texture Size` | Static_Bool | — | Only used for Pixel Depth Offset. This lets you manually specify the World Size of your texture to skip some expensive instructions that are normally used to determine the UV to World Size.Defaults to False. |
| `Manual Texture Size` | Scalar | — | Only used for Pixel Depth Offset. This lets you manually specify the World Size of your texture to skip some expensive instructions that are normally used to determine the UV to World Size. |
| `ClampMinMax` | Vector4 | — | Which Channel your heightmap texture uses. Uses Alpha channel by Default. |
| `Ray Direction` | Vector3 | — | Blank spacer input does nothing |
| `Transform To VertexNormal` | Static_Bool | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Parallax UVs` | This returns the input UVs with Parallax Offset. |
| `Offset Only` | The offsets only from the parallax. |
| `Intersection Mask` | The offsets only from the parallax. |
| `Pixel Depth Offset` | Pixel Depth Offset is used to give accurate intersection with other meshes as well as shadows cast by other meshes. Will cause a problem with Dynamic Shadows since the original depths will shadow the new offset depths. |
| `World Position` | World Position accounting for offset. Can be used to map virtual worldposition textures by subtracting this Z value as the vertex normal (or 0,0,1 for a floor). |
| `Material Complexity - Steps Debug` | Pixel Depth Offset is used to give accurate intersection with other meshes as well as shadows cast by other meshes. Will cause a problem with Dynamic Shadows since the original depths will shadow the new offset depths. |

## 4. 内部构成

内部节点 147 个；调用了 `CameraDirectionVector`、`ParallaxOcclusionMapping`、`TransformToZVector`、`VectorLength`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
