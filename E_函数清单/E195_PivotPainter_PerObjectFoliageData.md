# E195 · PivotPainter_PerObjectFoliageData

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter/PivotPainter_PerObjectFoliageData`
> 目录 `Engine_MaterialFunctions02/PivotPainter` · 3 入 12 出 · 38 个内部节点
> 菜单可见：true

## 1. 用途

Processes and organizes world position and angle information stored in the model's uvs by the Pivot Painter MAXScript.

> 以上是引擎写在函数资产上的原文，实读。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Optimized for Foliage Placement` | Static_Bool | — | Default value = false. Check if you processed the mesh using Pivot Painter with the optimize for Foliage Placement option checked. |
| `Wind Vector` | Vector4 | — | Needs to be replaced with wind vector. |
| `Optimized Vector` | Vector3 | — | Enter a local vector to be used as the elements rotation axis. If the optimized for foliage placement boolean is true. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Piv Position` | Returns the pivot point information for each element in world space. |
| `Element Rot Axis` | Returns a rotation axis for branches to be used with the "RotateAboutAxis" node. Leaves return the same information. Note: The angle is found by transforming a vector along the branch's x-axis from local to world space. Then the cross product is found between the wind direction and the transformed vector. |
| `Element X-Axis` | Returns a normalized vector pointing down the elements X-Axis. Which points from the pivot point toward the averaged center of the mesh. |
| `Random Value Per Element` | Returns a random value per element in the 0-1 range. |
| `Custom Alpha Values` | Returns the custom falloff values stored in the vertex alpha channel of the model. |
| `Normalized Wind Vector` | — |
| `Wind Accumulator` | Wind speed multiplied by time multiplied by -1. |
| `Wind Strength` | Returns wind strength. The magnitude of the wind vector found by calculating distance from the wind vector to 0. |
| `Wind Speed` | — |
| `Uniform Object Scale` | Returns a scalar value that is equal to the objects uniform scale. |
| `Object Scale XYZ` | Returns a scalar value that is equal to the objects uniform scale. |
| `Object PIvot Location` | Returns a scalar value that is equal to the objects uniform scale. |

## 4. 内部构成

内部节点 38 个；调用了 `ObjectLocalToWorldData`、`Wind`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
