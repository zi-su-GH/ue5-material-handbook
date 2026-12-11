# E261 · SplineBasedModelDeformation

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/SplineBasedModelDeformation`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 10 入 9 出 · 50 个内部节点
> 菜单可见：true

## 1. 用途

Deform a model around a spline that is created with the four control point inputs. P0 through P3. P0 and P3 are tangent handles.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `P0` | Vector3 | — | Control point. 3D world space position. |
| `P1` | Vector3 | — | Control point. 3D world space position. |
| `P2` | Vector3 | — | Control point. 3D world space position. |
| `P3` | Vector3 | — | Control point. 3D world space position. |
| `Thickness` | Vector2 | — | Automatically retains the model's intial scale. If desired enter a new value to scale the spline deformed models x and y local axes positions. |
| `Model height along deformation vector` | Scalar | — | This is the models local space height along the spline tangent. If a mesh is being deformed along it's z axis and the distance from the pivot point of the model to the top of the mesh, in local space, is 1 then you would enter 1 in this field. If the model's height were 10 then 10 should be entered. |
| `LocalDeformationVector` | Vector3 | — | Local axis that the model will use to map to the length of the spline. |
| `Local Position` | Vector3 | — | Automatically supplied. |
| `Optional Tangent Space Normal Map` | Vector3 | — | — |
| `Optional Greyscale Height Map` | Scalar | — | The intensity will determine amount of offset. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `World Position Offset` | Float（任意） | — |
| `Local Position Offset` | Float（任意） | — |
| `BiNormal (X)` | Float（任意） | local x axis |
| `Normal (Y)` | Float（任意） | local Y axis |
| `Tangent (Z)` | Float（任意） | local z |
| `World T Position` | Float（任意） | — |
| `Pixel normal (WS Cylindrical)` | Float（任意） | In world and does not include transform the original normals |
| `Pixel normal (WS Texture)` | Float（任意） | In world and does not include transform the original normals |
| `Debug Gradient` | Float（任意） | This returns the spline length values being used to drive the spline deformation (t). The values should stat at 0 (at the pivot location) and gradually become 1 near the furthest extent of the object from the pivot point in the direction of the deformation vector. |

## 4. 内部构成

内部节点 50 个；调用了 `BreakOutFloat2Components`、`CreateThirdOrthogonalVector`、`GenerateASpline`、`SafeNormalize`、`Transform3x3Matrix`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
