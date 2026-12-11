# E196 · PivotPainter_TreeData

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter/PivotPainter_TreeData`
> 目录 `Engine_MaterialFunctions02/PivotPainter` · 2 入 25 出 · 117 个内部节点
> 菜单可见：true

## 1. 用途

Processes and organizes world position and angle information stored in the model's uvs by the painter script. The outputs starting with (tree) process the models uv information as it would be stored by the  Pivot Painter MAXScript. The outputs starting with (Leaf) process the uv information as it would be stored by the per object pivot painting section of the script.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Max Dist for Parent Piv` | Scalar | — | This value should match the value that was used in the max script "Max Dist for Parent Piv" spinner while painting your asset. |
| `WindVector` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Branch Piv Position` | Float（任意） | Returns the pivot point information for each branch in world space. Leaves return the pivot point information of the branch they're attached to. |
| `Branch Wind Rot Axis` | Float（任意） | Returns a rotation axis for branches to be used with the "RotateAboutAxis" node. Leaves return the same information. Note: The angle is found by transforming a vector along the branch's x-axis from local to world space. Then the cross product is found between the wind direction and the transformed vector. |
| `Branch-X Axis Vector` | Float（任意） | Returns a normalized vector pointing down the branches x-axis. This is not typically needed for foliage animations unless it is needed for custom vector calculations. |
| `Branch flow Grad` | Float（任意） | Returns a gradient value in the direction of the blowing wind. |
| `Branch flow Grad 90 deg` | Float（任意） | Returns a gradient value across world space at a 90 degree angle to the wind. |
| `------------------------` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate | Empty |
| `Leaf Piv Position` | Float（任意） | Return the pivot position information in world space for each leaf. Branches return a value of (0,0,0). |
| `Leaf Rot Axis` | Float（任意） | Returns a rotation axis for leaves to be used with the "RotateAboutAxis" node. Branches return (0,0,0). Note: The angle is found by transforming a vector along the leaf's x-axis from local to world space. Then the cross product is found between the wind direction and the transformed vector. |
| `Leaf X-Axis Vector` | Float（任意） | Returns a normalized vector pointing down the branches x-axis. This is not typically needed for foliage animations unless it is needed for custom vector calculations. |
| `Leaf Mask` | Unknown | Returns a white mask for leaves. All branches are black. |
| `Leaf flow Grad` | Float（任意） | Returns a gradient value in the direction of the blowing wind. |
| `Leaf flow Grad 90 deg` | Float（任意） | Returns a gradient value across world space at a 90 degree angle to the wind. |
| `------------------------ ` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate | Empty |
| `Object  Pivot Point` | Float（任意） | — |
| `Object Orientation` | Float（任意） | — |
| `Object Rotation Axis` | Float（任意） | — |
| `Object Scale` | Float（任意） | — |
| `Object Flow Grad` | Float（任意） | Gradient aligned with the wind vector at object level in world space. |
| `Object Flow Grad 90 deg` | Float（任意） | Gradient aligned to the wind vector at a 90 degree angle at object level in world space. |
| `------------------------  ` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate | Empty |
| `WindStrength` | Float（任意） | 返回风力，即风向向量到 0 的距离。 |
| `Normalized Wind Vector` | Float（任意） | — |
| `WindSpeed` | Float（任意） | 风速乘时间。 |
| `------------------------   ` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate | Empty |
| `Black Mask` | Unknown | Returns a black value for surfaces that are painted black by the pivot painter tool. This mask only works in the vertex shader. |

## 4. 内部构成

内部节点 117 个；调用了 `AddComponents`、`ObjectScale`、`SafeNormalize`、`Wind`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
