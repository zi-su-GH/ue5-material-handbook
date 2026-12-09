# D027 · 修正绕轴旋转法线 FixRotateAboutAxisNormals

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/FixRotateAboutAxisNormals`
> 目录 `Engine_MaterialFunctions02` · 5 入 4 出 · 19 个内部节点
> 引擎描述：Use this material function in conjunction with a rotate about axis based vertex shader to update the vertex normals so they rotate with and match the vertex shaders motion.
> 入选依据：入度 2

---

## 1. 用途

配合 `RotateAboutAxis` 使用，修正顶点旋转后法线没有跟着转的问题。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Rotation Axis` | Vector3 | — | Use the same rotation axis used to rotate your models vertices. |
| `Rotation Angle` | Vector3 | — | Use the same rotation angle used to rotate your models vertices. |
| `World Space Vertex Normals` | Vector3 | — | Filled by VertexNormalWS by default |
| `Movement Mask` | Scalar | — | This value modulates the amount of normal deformation. Which means it can be used as a mask. |
| `Normals Pivot` | Vector3 | — | When transforming normalized vectors, the pivot for this function should be at the coordinate origin. In most cases this would be 0,0,0 |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `New Tangent Space Vertex Normal` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the "BaseNormal" in the BlendAngleCorrectedNormals material function. Your Normal map should be used as the "AdditionalNormal" input. The result should go into the material normal input. |
| `New Tangent Space Vertex Normal RG` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the |
| `New Tangent Space Vertex Normal B` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the |
| `New World Space Vertex Normal` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
