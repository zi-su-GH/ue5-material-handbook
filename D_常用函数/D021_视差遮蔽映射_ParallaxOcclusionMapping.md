# D021 · 视差遮蔽映射 ParallaxOcclusionMapping

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ParallaxOcclusionMapping`
> 目录 `Engine_MaterialFunctions01/Texturing` · 15 入 7 出 · 127 个内部节点
> 引擎描述：Parallax Occlusion Mapping uses Ray Tracing to find the correct offsets at each point. Keep in mind that the material cost will not be easily trackable using the instruction count or shader complexity view due to the nature of the loops involved. Use the debug emissive colors to get an idea of expense based on your specified Min and Max Step sizes.
> 入选依据：入度 3

---

## 1. 用途

射线步进伪造真实凹凸与自阴影，127 个节点。引擎警告其开销不能用指令数估算。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Heightmap Texture` | Texture2D | — | `Custom#20`.Tex、`Custom#21`.Tex | The Texture Object containing your Heightmap |
| `Height Ratio` | Scalar | — | `Multiply#19`.A、`Custom#21`.TexHeight、`Divide#46`.B 等 5 处 | This is how 'deep' the heightmap is in relation to its width. Typical values are between 0.05 and 0.1. |
| `Min Steps` | Scalar | — | `LinearInterpolate`.B | The Min steps is how many steps will be used when looking downward at the material. Typically fewer steps are required when looking down since there is less resulting offset. |
| `Max Steps` | Scalar | — | `LinearInterpolate`.A | The Max Steps is how many steps will be performed at glancing angles where more steps are typically necessary. |
| `UVs` | Vector2 | — | `Add#3`.A | The coordinates to use for mapping. Can be used with worldposition V2 values as well. |
| `Heightmap Channel` | Vector4 | — | `Custom#20`.HeightMapChannel、`Custom#21`.HeightMapChannel | Which Channel your heightmap texture uses. Uses Alpha channel by Default. |
| `Reference Plane` | Scalar | — | `OneMinus#1` | The relative point from which the parallax will be applied. When 1 or higher, all parallax will be downwards. When 0, all parallax will be upwards. |
| `Use World Coordinates` | Static_Bool | — | `StaticSwitch#1`.Value | If using world coordinates as the UVs, the shader needs to skip the tangent->world transform. This saves a few instructions. Default = FALSE |
| `Specify Manual Texture Size` | Static_Bool | — | `StaticSwitch#2`.Value | Only used for Pixel Depth Offset. This lets you manually specify the World Size of your texture to skip some expensive instructions that are normally used to determine the UV to World Size.Defaults to False. |
| `Manual Texture Size` | Scalar | — | `Multiply#3`.B | Only used for Pixel Depth Offset. This lets you manually specify the World Size of your texture to skip some expensive instructions that are normally used to determine the UV to World Size. |
| `Render Shadows (Occlusion Mapping)` | Static_Bool | — | `StaticSwitch#5`.Value、`StaticSwitch#6`.Value | By default Shadows are disabled for performance. This allows static switching to make the Parallax Only case much cheaper. Occlusion mapping always runs 1 extra step in order to fix an artifact caused by using variable View steps with Fixed shadow steps. |
| `Light Vector` | Vector3 | — | `Multiply#56`.A | For the occlusion pass, the light vector needs to be specified. It is suggested to use a Material Parameter Collection to define the vector using a simple level or actor blueprint. |
| `Shadow Steps` | Scalar | — | `Custom#21`.ShadowSteps | How many steps to use for the shadow occlusion pass. |
| `Shadow Penumbra` | Scalar | — | `Custom#21`.k | Defines how hard or soft the shadows are. The number is not in degrees since that would cost slightly more to convert to degrees. |
| `Transform To VertexNormal` | Static_Bool | — | `StaticSwitch#3`.Value | — |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Parallax UVs` | `FeatureLevelSwitch#0` | This returns the input UVs with Parallax Offset. |
| `Offset Only` | `FeatureLevelSwitch#1` | The offsets only from the parallax. |
| `Shadow` | `FeatureLevelSwitch#5` | This is the shadow from the specified light vector. The color is black; to colorize add a color and clamp to 1 before multiplying by your basecolor. This shadow method will be obsolete once pixel depth offset works in the main dynamic shadow pass. |
| `Pixel Depth Offset` | `FeatureLevelSwitch#4` | Pixel Depth Offset is used to give accurate intersection with other meshes as well as shadows cast by other meshes. Will cause a problem with Dynamic Shadows since the original depths will shadow the new offset depths. |
| `World Position` | `Subtract` | World Position accounting for offset. Can be used to map virtual worldposition textures by subtracting this Z value as the vertex normal (or 0,0,1 for a floor). |
| `Tangent Light Vector` | `Transform#18` | The Light Vector Transformed into Tangent Space. Useful for custom effects using the lighting. |
| `Material Complexity - Steps Debug` | `Custom#5` | Pixel Depth Offset is used to give accurate intersection with other meshes as well as shadows cast by other meshes. Will cause a problem with Dynamic Shadows since the original depths will shadow the new offset depths. |

## 4. 内部结构

共 127 个节点：`FunctionInput` ×17、`Multiply` ×12、`Divide` ×10、`ComponentMask` ×8、`Constant` ×8、`FunctionOutput` ×7、`MaterialFunctionCall` ×6、`StaticSwitch` ×5、`CameraVectorWS` ×4、`Abs` ×4、`FeatureLevelSwitch` ×4、`QualitySwitch` ×4、`StaticBool` ×4、`Custom` ×3、`DDX` ×3、`DDY` ×3、`DotProduct` ×2、`VertexNormalWS` ×2、`Transform` ×2、`Floor` ×2、`WorldPosition` ×2、`Add` ×2、`AppendVector` ×2、`OneMinus` ×2、`TextureCoordinate` ×1、`LinearInterpolate` ×1、`TextureObject` ×1、`Max` ×1、`Distance` ×1、`Normalize` ×1、`ScalarParameter` ×1、`Subtract` ×1、`Clamp` ×1。

关键参数：`Constant` = 0；`Constant` = 1；`ScalarParameter` 参数名 `Max Expensive Steps Debug Color`。

内部调用：`CameraDirectionVector`、`TransformToZVector`、`VectorLength`。

连线 165 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
