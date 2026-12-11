# E036 · RayMarchHeightMap

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Density/RayMarchHeightMap`
> 目录 `Engine_MaterialFunctions01/Density` · 12 入 3 出 · 67 个内部节点
> 菜单可见：true

## 1. 用途

This function Ray Marches a heightmap to return shadow density.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture Object` | Texture2D | — | The texture containing the heightmap to ray march. |
| `UVs` | Vector2 | — | The UVs to use. If this is for a flipbook, plug in the flipbook UVs here. |
| `Light Vector WorldSpace` | Vector3 | — | The Light Vector to trace towards in World Space. The vector will be transformed into tangent space inside of the function. |
| `Max Steps` | Scalar | — | The max number of steps to trace. The tracer will exit early if it crosses the UV border. |
| `Shadow Density` | Scalar | — | This controls the density of the shadow result. |
| `Start Bias` | Scalar | — | Starting directly at the surface of the heightmap can cause more artifacts and does not look very volumetric. Starting the trace a bit below the surface improves quality and approximates an integration of multiple nested density/lighting deep much better. |
| `Height Scale` | Scalar | — | This setting lets you scale the height of the heightmap. |
| `Trace Distance` | Scalar | — | This defaults to 1 which means the function will trace across 1 UV width. Using smaller values can give higher quality results if you do not need to trace the entire UV width, such as for very dense smoke where the shadows would accumulate to black more quickly. |
| `SubUV Frames` | Vector2 | — | For non SubUV textures leave this value at 1, otherwise set this to equal the number of X,Y frames. |
| `Animation Phase` | Scalar | — | This is the 0-1 animation phase of the SubUV, if any. |
| `Temporal Jitter` | Static_Bool | — | — |
| `Heightmap Channel` | Vector4 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Light Energy` | Float（任意） | — |
| `Raw Heightmap Value` | Float（任意） | This is a single lookup used from the specified heightmap texture and channel. |
| `Step Complexity` | Vector3 | Step Complexity can show how the cost of this function is dependent on viewing angle and lighting direction and number of steps, as well as the heightmap content. |

## 4. 内部构成

内部节点 67 个；调用了 `1Dto2DIndex`、`BeersLaw`、`BoxIntersection`、`BreakOutFloat2Components`、`MakeFloat3`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
