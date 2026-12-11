# E193 · PivotPainter_HierarchyData

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter/PivotPainter_HierarchyData`
> 目录 `Engine_MaterialFunctions02/PivotPainter` · 1 入 10 出 · 92 个内部节点
> 菜单可见：true

## 1. 用途

Processes and organizes world position and angle information stored in the model's uvs by the Pivot Painter MAXScript.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Max Dist for Parent Piv` | Scalar | — | This value should match the value that was used in the max script "Max Dist for Parent Piv" spinner while painting your asset. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Parent Piv Position` | Float（任意） | Returns the pivot point information for each parent in world space. Children return the pivot point information of the parent they're attached to. |
| `Parent X Axis Vector` | Float（任意） | Returns a normalized vector pointing down the parent's x-axis. |
| `------------------------` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate | Empty |
| `Child Piv Position` | Float（任意） | Return the pivot position information in world space for each child. Parents return a value of (0,0,0). |
| `Child X-Axis Vector` | Float（任意） | Returns a normalized vector pointing down the parent's x-axis. |
| `------------------------ ` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate | Empty |
| `Object  Pivot Point` | Float（任意） | — |
| `Object Orientation` | Float（任意） | — |
| `Object Scale` | Float（任意） | — |
| `Black Mask` | Unknown | Returns a black value for surfaces that are painted black by the pivot painter tool. This mask only works in the vertex shader. |

## 4. 内部构成

内部节点 92 个；调用了 `AddComponents`、`ObjectScale`、`ProtectFrom0`、`SafeNormalize`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
