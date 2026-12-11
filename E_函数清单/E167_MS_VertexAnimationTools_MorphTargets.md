# E167 · MS_VertexAnimationTools_MorphTargets

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/MAXScripts/MS_VertexAnimationTools_MorphTargets`
> 目录 `Engine_MaterialFunctions02/MAXScripts` · 6 入 6 出 · 51 个内部节点
> 菜单可见：true

## 1. 用途

This material function will apply the VertexAnimationTools morph target to an appropriate static mesh.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Morph Animation` | Scalar | — | 0-based number that is used to indicate what stage of the morph target animation is being used. If "0-1 Animation Value?" is set to true then 1 will represent the last frame of the animation otherwise the last frame will be equal to the number of frames -1. |
| `Morph Texture` | Texture2D | — | Insert the .EXR texture here. |
| `Morph Normal` | Texture2D | — | Input the morph texture ending with _Normal. |
| `Number of Morph Targets` | Scalar | — | 1-based number indicating the number of morph targets in the morph texture. |
| `0-1 Animation Value?` | Static_Bool | — | Defaults to true. Alternative is that each full number value will transition 1 morph target |
| `Morph Target UV` | Vector2 | — | This value should remain UV 1 unless the mesh was processed with another uv coordinate index. This feature was added after 4.13. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Pixel Shader World Vertex Normal (See tooltip)` | Float（任意） | Note: Due to certain limitations, this output pin should be used instead of tangent space normals. Transforming the normals to tangent space should be avoided. Plug this output pin directly into the materials normal input and UNCHECK Tangent Space Normals in the materials properties. This value only puts out the meshes deformed vertex normal if the custom uv inputs are attached. Also, one mustn't use vertex normal in their base shader when applying this technique. The vertex normals do not get updated and therefore that node will produce incorrect results. |
| `Pixel Shader Tangent Vertex Normal (See tooltip)` | Float（任意） | Note: Tangent Space normals may create surface artifacts. Ideally, one should use the world space normal output above and plug it directly into the normals material input. Tangent Space Normals should be unchecked in the shader when using world space normals. This value only puts out the meshes deformed vertex normal if the custom uv inputs are attached. Also, one mustn't use vertex normal in their base shader when applying this technique. The vertex normals do not get updated and therefore that node will produce incorrect results. |
| `World Position Offset` | Float（任意） | Outputs morph target offsets |
| `Custom UV 2 (Needed)` | Float（任意） | Connecting this Output pin to Custom UV 2 will enable the normal output pin to work correctly. This will allow you to sample the noraml texture in the vertex shader and then pass it to the normal input in the pixel shader. |
| `Custom UV 3 (Needed)` | Float（任意） | — |
| `Vert shader Normal (Advanced)` | Float（任意） | This feature won't be needed for most uses. If you do however need the deformed normal in the vertex shader, then you should use this value instead of the other normal output. This cannot be used in the pixel shader. |

## 4. 内部构成

内部节点 51 个；调用了 `BreakOutFloat2Components`、`BreakOutFloat3Components`、`GradientMap_Multi`、`TimeWithSpeedVariable`、`UnpackNormalFromFloat`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
