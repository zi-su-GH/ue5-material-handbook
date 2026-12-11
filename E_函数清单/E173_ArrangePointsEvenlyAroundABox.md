# E173 · ArrangePointsEvenlyAroundABox

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/ArrangePointsEvenlyAroundABox`
> 目录 `Engine_MaterialFunctions02/Math` · 7 入 2 出 · 83 个内部节点
> 菜单可见：true

## 1. 用途

This material function will evenly arrange points around a box. The dimensions and basis vectors are inputs along with a 0-1 placement value. This can be useful for evenly distributing models around an analytically described shape.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `X Vector` | Vector3 | — | Define the box's x basis vector and the length along it's axis. |
| `Y Vector` | Vector3 | — | Define the box's Y basis vector and the length along it's axis. |
| `Z Vector` | Vector3 | — | Define the box's z basis vector and the length along it's axis. |
| `Position` | Vector3 | — | This defines the boxes Center Location |
| `Relative Pivot Location` | Vector3 | — | — |
| `XY Phase (0-1)` | Scalar | — | — |
| `Z Phase (0-1)` | Scalar | — | This value will place the points along the defined z vector. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Point Around Box` | Float（任意） | If you wish to use this to generate a box in world space via world position offset, subtract world position from this output before running it into world position offset. |
| `World normal` | Float（任意） | This is the world normal for the outward facing surface. |

## 4. 内部构成

内部节点 83 个；调用了 `Transform3x3Matrix`、`VectorLength`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
