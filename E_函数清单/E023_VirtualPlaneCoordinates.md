# E023 · VirtualPlaneCoordinates

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Coordinates/VirtualPlaneCoordinates`
> 目录 `Engine_MaterialFunctions01/Coordinates` · 4 入 3 出 · 34 个内部节点
> 菜单可见：true

## 1. 用途

Virtual coordinates for a raytraced plane, in world units

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Plane Normal Axis` | Vector3 | — | — |
| `Plane X Axis` | Vector3 | — | By default, the x axis or tangent vector is defined as the cross product of the Normal and 0,0.00015,1. You can specify a manual tangent vector here. |
| `Plane Center` | Vector3 | — | The center location of the virtual Plane |
| `UV Scale` | Vector2 | — | The size of the virtual plane |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `UVs` | Float（任意） | The 2D UVs of the virtual plane coordinates. |
| `World Position` | Float（任意） | The world position at each point on the virtual plane. |
| `World Position - Centered` | Float（任意） | The world position centered on the specified position. This means position will be 0,0,0 at the specified center. |

## 4. 内部构成

内部节点 34 个；调用了 `CreateThirdOrthogonalVector`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
