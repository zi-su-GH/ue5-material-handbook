# E131 · FixRotateAboutAxisNormals2

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/FixRotateAboutAxisNormals2`
> 目录 `Engine_MaterialFunctions02` · 4 入 4 出 · 17 个内部节点
> 菜单可见：false

## 1. 用途

Use this material function in conjunction with a rotate about axis based vertex shader to update the vertex normals so they rotate with and match the vertex shaders motion.

> 以上是引擎写在函数资产上的原文，实读。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Rotation Axis` | Vector3 | — | Use the same rotation axis used to rotate your models vertices. |
| `Rotation Angle` | Vector3 | — | Use the same rotation angle used to rotate your models vertices. |
| `World Space Vertex Normals` | Vector3 | — | Filled by VertexNormalWS by default |
| `Movement Mask` | Scalar | — | This value modulates the amount of normal deformation. Which means it can be used as a mask. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `New Tangent Space Vertex Normal` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the "BaseNormal" in the BlendAngleCorrectedNormals material function. Your Normal map should be used as the "AdditionalNormal" input. The result should go into the material normal input. |
| `New Tangent Space Vertex Normal RG` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the |
| `New Tangent Space Vertex Normal B` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the |
| `New World Space Vertex Normal` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the |

## 4. 内部构成

内部节点 17 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
