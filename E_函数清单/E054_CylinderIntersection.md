# E054 · CylinderIntersection

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Math/CylinderIntersection`
> 目录 `Engine_MaterialFunctions01/Math` · 7 入 7 出 · 145 个内部节点
> 菜单可见：true

## 1. 用途

Returns an analytical intersection for a cylinder of the specified coordinates.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Origin` | Vector3 | — | The center of the cylinder. Defaults to Actor Position. |
| `Radius` | Scalar | — | The X axis is the axis used to apply non uniform scale along. Defaults to the local X axis of the mesh the material is applied to. |
| `Z Axis` | Vector3 | — | The Z axis is the axis along the length of the cylinder. Defaults to the local Z axis of the mesh the material is applied to. |
| `X Axis` | Vector3 | — | The X axis is the axis used to apply non uniform scale along. Defaults to the local X axis of the mesh the material is applied to. |
| `XY Scale` | Vector2 | — | The X axis is the axis used to apply non uniform scale along. Defaults to the local X axis of the mesh the material is applied to. |
| `Capped?` | Static_Bool | — | By default the cylinder will have end caps defined by the Z min and Z max but instructions can be saved when calculating infinite cylinders by setting this to true. |
| `Z Min-Max` | Vector2 | — | The X axis is the axis used to apply non uniform scale along. Defaults to the local X axis of the mesh the material is applied to. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Ray Entry Position` | Float（任意） |
| `Ray Exit Position` | Float（任意） |
| `Cylinder Thickness` | Unknown |
| `Opacity Mask` | Unknown |
| `Normal` | Float（任意） |
| `T0` | Unknown |
| `T1` | Unknown |

## 4. 内部构成

内部节点 145 个；调用了 `BreakOutFloat2Components`、`CreateThirdOrthogonalVector`、`InverseTransformMatrix`、`MakeFloat3`、`QuadraticFormula`、`Transform3x3Matrix`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
