# E212 · FlowMaps

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/Flowmaps`
> 目录 `Engine_MaterialFunctions02/Texturing` · 9 入 5 出 · 93 个内部节点
> 菜单可见：true

## 1. 用途

Pushes the Diffuse and Normal textures along the flow map vectors. See Material'/Engine/Functions/Engine_MaterialFunctions02/ExampleContent/FlowMaps.FlowMaps' for setting suggestions or additional techniques.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Diffuse` | Texture2D | — | This can be any texture not just a diffuse map. The rgb and alpha values are returned. |
| `Normal Map` | Texture2D | — | — |
| `Flow Vector Map (see tooltip)` | Vector2 | — | Flow direction from -1 to 1. Modulating the flowmap with a macro noise texture may help reduce tiling artifacts. Please note: There is a discrepancy between 3DS Max/Mayas representation of uvs and Unreals. The green channel is inverted. If the provided Photoshop action is used to generate the flow vector maps then this inversion will be corrected. Also note that any textures used as flow maps should have sRGB in the texture properties window disabled. Using low resolution textures with vector displacement texture compression enabled is preferable. |
| `UV texture 2 offset` | Vector2 | — | — |
| `Time (see tooltip)` | Scalar | — | Adding a large scale noise map to time will help offset any tiling artifacts. |
| `UVs` | Vector2 | — | — |
| `useMipLevel` | Static_Bool | — | — |
| `Texture Size` | Vector2 | — | Input the diffuse or normal maps XY Size. (1024x1024 for example) |
| `Texture Mip Bias` | Scalar | — | Numbers larger than one will make your diffuse and normal texture maps textures blurry. This is useful for shorelines. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Diffuse` | Float（任意） | — |
| `Diffuse Alpha` | Float（任意） | — |
| `Normal` | Float（任意） | — |
| `Distortion` | Float（任意） | R= amount of distortion for lerp sample A. G= distortion amount for Lerp input B. B= Lerp Alpha. A= Lerped Distortion amounts. This is useful for modulating normals by the amount of movement that occurs in the texture. I.e. Lerp ((0,0,1), (This nodes normal output), (This nodes distortions alpha channel)) to only display the normals where the waves are currently highest. |
| `UVs` | Float（任意） | R= amount of distortion for lerp sample A. G= distortion amount for Lerp input B. B= Lerp Alpha. A= Lerped Distortion amounts. This is useful for modulating normals by the amount of movement that occurs in the texture. I.e. Lerp ((0,0,1), (This nodes normal output), (This nodes distortions alpha channel)) to only display the normals where the waves are currently highest. |

## 4. 内部构成

内部节点 93 个；调用了 `AddComponents`、`BlendAngleCorrectedNormals`、`ComputeMipLevel`、`LinearSine`、`MakeVectorsOrthogonal`、`TimeWithSpeedVariable`、`Transform3x3Matrix`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
