# E224 · ObjectAlignedVirtualPlaneCoordinates

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/UVs/ObjectAlignedVirtualPlaneCoordinates`
> 目录 `Engine_MaterialFunctions02/UVs` · 6 入 2 出 · 50 个内部节点
> 菜单可见：true

## 1. 用途

Draws 2d coordinate at a specified alignment and position.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Projection Pivot Position` | Vector3 | — |
| `Plane Depth Offset` | Scalar | — |
| `Coordinate Scale (WS)` | Scalar | — |
| `World Space Projection Normal` | Vector3 | — |
| `World Space Projection Tangent` | Vector3 | — |
| `World Space Projection Binormal` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Center Aligned UV Plane` | Float（任意） |
| `Non Biased Coordinates` | Float（任意） |

## 4. 内部构成

内部节点 50 个；调用了 `ObjectScale`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
