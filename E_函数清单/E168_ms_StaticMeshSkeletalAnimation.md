# E168 · ms_StaticMeshSkeletalAnimation

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/MAXScripts/ms_StaticMeshSkeletalAnimation`
> 目录 `Engine_MaterialFunctions02/MAXScripts` · 8 入 3 出 · 34 个内部节点
> 菜单可见：true

## 1. 用途

This material function decodes the skeletal mesh animation textures and bone index data packed by the 3DS MAXScript located here: ...Engine\Extras\3dsMaxScripts\StaticMeshSkeletalAnimation.ms. For more information please refer to the guide button with the script and online documentation.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Animation Phase` | Scalar | — | Enter a 0-1 value as a lookup into the animation texture. |
| `Rest Pose Texture` | Texture2D | — | — |
| `Position Animation` | Texture2D | — | — |
| `Rotation Animation` | Texture2D | — | — |
| `World Space Normals` | Vector3 | — | — |
| `Vertex Shader Bone Index` | Scalar | — | — |
| `Pixel Shader Bone Index` | Scalar | — | Input the vertex alpha or a channel from the UV that was used to store the bone index in the script. |
| `World Position` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `World Position Offset` | Float（任意） |
| `World Space Normals` | Float（任意） |
| `Advanced: Mesh Rotation Axis And Angle` | Float（任意） |

## 4. 内部构成

内部节点 34 个；调用了 `FixRotateAboutAxisNormals`、`MakeFloat2`、`SafeNormalize`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
