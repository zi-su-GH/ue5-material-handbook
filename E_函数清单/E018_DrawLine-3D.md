# E018 · DrawLine-3D

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Coordinates/DrawLine-3D`
> 目录 `Engine_MaterialFunctions01/Coordinates` · 6 入 1 出 · 62 个内部节点
> 菜单可见：true

## 1. 用途

Draws a line between 2 points using supplied 3D coordinates.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Coordinates` | Vector3 | — |
| `P0` | Vector3 | — |
| `P1` | Vector3 | — |
| `Line Width` | Scalar | — |
| `Edge Falloff` | Scalar | — |
| `Square Corners?` | Static_Bool | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Unknown |

## 4. 内部构成

内部节点 62 个；调用了 `CreateThirdOrthogonalVector`、`VectorLength`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
