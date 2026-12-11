# E222 · WorldAlignedTextures_Complex_OptimizationAttempt

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/WorldAlignedTextures_Complex_OptimizationAttempt`
> 目录 `Engine_MaterialFunctions02/Texturing` · 22 入 15 出 · 148 个内部节点
> 菜单可见：false

## 1. 用途

在世界空间平铺贴图。

> 引擎写在函数资产上的说明，实读；中文是译的。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Diffuse Texture Object` | Texture2D | — | — |
| `TextureSize` | Vector3 | — | 贴图在世界空间里的尺寸（厘米）。 |
| `Texture Size Z projection` | Vector3 | — | 贴图在世界空间里的尺寸（厘米）。 |
| `Use seperate settings for Z projection` | Static_Bool | — | — |
| `Use seperate texture for Z projection` | Static_Bool | — | — |
| `Z Plane Diffuse Texture Object` | Texture2D | — | — |
| `      -------------` | Static_Bool | — | ------------- |
| `ProjectionTransitionContrast` | Scalar | — | — |
| `Use Texture Alpha Heightmap to Refine the Transistion` | Static_Bool | — | Defaults to false. |
| `HeightLerpTransitionContrast` | Scalar | — | — |
| `PickTheDiffuseHeightChannel` | Static_Bool | — | 默认关。 |
| `TheDiffuseHeightChannel` | Vector4 | — | (If pick the diffuse height channel == true) (1,0,0,0) will use the diffuse red channel as the height map. (0,1,0,0) will use the green channel etc. |
| `    -------------` | Static_Bool | — | ------------- |
| `NormalTextureObject` | Texture2D | — | — |
| `World Space Normals` | Static_Bool | — | This switch defaults to true. If left true ensure that tangent space normals is turned off in the shaders properties panel. . |
| `UseHighQualityNormals` | Static_Bool | — | This switch defaults to true |
| `OptimizeHighQualityNormals (see comment)` | Static_Bool | — | This switch defaults to false. This switch moves several operations out of the pixel shader and into the vertex shader. Which should be faster to run in most cases. Enable high quality normals and connect all of the UV outputs. from this function to the corresponding custom uv inputs on the base shader. Multiple world aligned normal functions can use this technique at the same time. Only one node needs to connect to the uv inputs. |
| `  -------------` | Static_Bool | — | ------------- |
| `Export Float 4` | Static_Bool | — | 默认关。 |
| `     -------------` | Static_Bool | — | ------------- |
| `WorldPosition` | Vector3 | — | — |
| `World Space Normal` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `XYZ Diffuse Texture` | Float（任意） |
| `XY Diffuse Texture` | Float（任意） |
| `Z Diffuse Texture` | Unknown |
| `-------------` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate |
| `Normal XYZ Texture` | Unknown |
| `Normal XYZ Flat Top` | Unknown |
| `Normal XY Texture` | Unknown |
| `Normal Z Texture` | Unknown |
| `-------` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate |
| `Opti Normal - Custom UV 2` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate |
| `Opti Normal - Custom UV 3` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate |
| `Opti Normal - Custom UV 4` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate |
| `Opti Normal - Custom UV 5` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate |
| `Opti Normal - Custom UV 6` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate |
| `Opti Normal - Custom UV 7` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate |

## 4. 内部构成

内部节点 148 个；调用了 `CheapContrast`、`HeightLerpWithTwoHeightMaps`、`WorldAlignedNormals_HighQuality`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（中译）*
