# E204 · StaticMeshDecal_Function

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/StaticMeshDecals/StaticMeshDecal_Function`
> 目录 `Engine_MaterialFunctions02/StaticMeshDecals` · 3 入 5 出 · 49 个内部节点
> 菜单可见：true

## 1. 用途

Use this function with "1x1x1_Box_Pivot_-XYZ" to draw decal like projections on to surfaces. The material should use shader domains other than the decal domain.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `XYZ Opacity Falloff Hardness` | Vector3 | — |
| `Camera Clip Mask Distance` | Scalar | — |
| `Local Projection Angle Mask Vector And Falloff Power (V4)` | Vector4 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `0-1 RGB UVW` | Float（任意） |
| `Combined Mask` | Float（任意） |
| `Extent bounds masks` | Float（任意） |
| `Camera Clip Mask` | Float（任意） |
| `Projection Angle Mask` | Float（任意） |

## 4. 内部构成

内部节点 49 个；调用了 `BreakOutFloat3Components`、`ComponentBasisVectors`、`ObjectPivotPoint`、`ObjectScale`、`WorldPositionBehindTranslucency`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
