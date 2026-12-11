# E256 · Gravity_WPO

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/Gravity_WPO`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 3 入 2 出 · 14 个内部节点
> 菜单可见：true

## 1. 用途

Find the velocity and updated position of an object that's falling on earth.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Fall Start Time` | Scalar | — |
| `Gravitational Acceleration` | Vector3 | — |
| `Current Time` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Offset From Start Position` | Float（任意） |
| `Instantaneous Velocity` | Float（任意） |

## 4. 内部构成

内部节点 14 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
