# D027 · 修正绕轴旋转法线 FixRotateAboutAxisNormals

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/FixRotateAboutAxisNormals`
> 目录 `Engine_MaterialFunctions02` · 5 入 4 出 · 19 个内部节点
> 引擎描述：Use this material function in conjunction with a rotate about axis based vertex shader to update the vertex normals so they rotate with and match the vertex shaders motion.
> 入选依据：入度 2

---

## 1. 用途

配合 `RotateAboutAxis` 使用，修正顶点旋转后法线没有跟着转的问题。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Rotation Axis` | Vector3 | — | `RotateAboutAxis`.NormalizedRotationAxis | Use the same rotation axis used to rotate your models vertices. |
| `Rotation Angle` | Vector3 | — | `RotateAboutAxis`.RotationAngle | Use the same rotation angle used to rotate your models vertices. |
| `World Space Vertex Normals` | Vector3 | — | `RotateAboutAxis`.Position、`Reroute` | Filled by VertexNormalWS by default |
| `Movement Mask` | Scalar | — | `Multiply`.A | This value modulates the amount of normal deformation. Which means it can be used as a mask. |
| `Normals Pivot` | Vector3 | — | `RotateAboutAxis`.PivotPoint | When transforming normalized vectors, the pivot for this function should be at the coordinate origin. In most cases this would be 0,0,0 |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `New Tangent Space Vertex Normal` | `Transform` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the "BaseNormal" in the BlendAngleCorrectedNormals material function. Your Normal map should be used as the "AdditionalNormal" input. The result should go into the material normal input. |
| `New Tangent Space Vertex Normal RG` | `ComponentMask#2` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the |
| `New Tangent Space Vertex Normal B` | `ComponentMask#3` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the |
| `New World Space Vertex Normal` | `Normalize` | It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the |

## 4. 内部结构

共 19 个节点：`FunctionInput` ×5、`FunctionOutput` ×4、`ComponentMask` ×2、`RotateAboutAxis` ×1、`VertexNormalWS` ×1、`Constant` ×1、`Multiply` ×1、`Add` ×1、`Normalize` ×1、`Transform` ×1、`Reroute` ×1。

关键参数：`Constant` = 0。

全部连线（上游 → 下游.引脚）：

```
`Transform` → 输出 `New Tangent Space Vertex Normal`
输入 `Rotation Axis` → `RotateAboutAxis`.NormalizedRotationAxis
输入 `Rotation Angle` → `RotateAboutAxis`.RotationAngle
输入 `Normals Pivot` → `RotateAboutAxis`.PivotPoint
输入 `World Space Vertex Normals` → `RotateAboutAxis`.Position
输入 `Movement Mask` → `Multiply`.A
`RotateAboutAxis` → `Multiply`.B
`Multiply` → `Add`.A
`Reroute` → `Add`.B
`Add` → `Normalize`.VectorInput
`Normalize` → `Transform`
`VertexNormalWS` → 输入 `World Space Vertex Normals`.Preview
`ComponentMask#2` → 输出 `New Tangent Space Vertex Normal RG`
`ComponentMask#3` → 输出 `New Tangent Space Vertex Normal B`
`Transform` → `ComponentMask#2`
`Transform` → `ComponentMask#3`
`Normalize` → 输出 `New World Space Vertex Normal`
常量 0 → 输入 `Normals Pivot`.Preview
输入 `World Space Vertex Normals` → `Reroute`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
