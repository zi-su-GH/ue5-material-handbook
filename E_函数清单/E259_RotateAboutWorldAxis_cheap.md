# E259 · RotateAboutWorldAxis_cheap

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/RotateAboutWorldAxis_cheap`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 3 入 3 出 · 76 个内部节点
> 菜单可见：true

## 1. 用途

This function cheaply rotates objects around world axes. Input the angle you would like to use and attach the output to world position offset.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Rotation Amount` | Scalar | — | A value of one is equal to one full rotation. |
| `PivotPoint` | Vector3 | — | World space location of pivot point to rotate around. The default value is the model's pivot point. |
| `WorldPosition` | Vector3 | — | World space location of individual vertices. The WorldPosition node is typically used. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `X-Axis` | Float（任意） | Cheaply rotates the object around the world X-axis. |
| `Z-Axis` | Float（任意） | Cheaply rotates the object around the world Z-axis. |
| `Y-Axis` | Float（任意） | Cheaply rotates the object around the world Y-axis. |

## 4. 内部构成

内部节点 76 个；调用了 `ObjectPivotPoint`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
