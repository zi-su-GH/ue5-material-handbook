# E251 · AlignMeshToTheCamera

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/AlignMeshToTheCamera`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 6 入 5 出 · 38 个内部节点
> 菜单可见：true

## 1. 用途

Aligns a static mesh to the camera and allows the user to rotate the mesh by altering the objects basis vectors.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `WS Normals` | Vector3 | — | Enter the models world space normals. |
| `WorldPosition` | Vector3 | — | — |
| `PivotLocation` | Vector3 | — | — |
| `Custom Object Basis 1` | Vector3 | — | — |
| `Custom Object Basis 2` | Vector3 | — | — |
| `Custom Object Basis 3` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Rotated Normals` | Float（任意） |
| `World Position Offset` | Float（任意） |
| `test WPO` | Float（任意） |
| `CameraXVector` | Float（任意） |
| `Undeformed Pixel Shader World Position` | Float（任意） |

## 4. 内部构成

内部节点 38 个；调用了 `CameraVectorWithWPOOptions`、`ComponentPivotLocation`、`InverseTransformMatrix`、`MakeVectorsOrthogonal`、`ObjectScale`、`Transform3x3Matrix`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
