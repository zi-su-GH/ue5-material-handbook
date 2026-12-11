# E127 · 3PointLevels

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/3PointLevels`
> 目录 `Engine_MaterialFunctions02` · 8 入 1 出 · 37 个内部节点
> 菜单可见：true

## 1. 用途

Remaps 0-1 values by linearly interpolating through 3 new values.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture` | Scalar | — | Pick a value from the input image that will get replaced with the value from Middle Value. |
| `New Black Value` | Scalar | — | Set the new value for the previous value of 0. |
| `New Middle Value` | Scalar | — | Replaces the old value that matches the Middle Point input value. |
| `New White Value` | Scalar | — | Set the new value for the previous value of 1. |
| `Middle Point` | Scalar | — | Pick a value from the input image that will get replaced with the value from Middle Value. |
| `Define Interpolation Curve` | Static_Bool | — | Pick a value from the input image that will get replaced with the value from Middle Value. |
| `Interpolation Power` | Scalar | — | A power node applied to the linear interpolation. This defines the curve of the interpolation. |
| `Invert Interpolation Power` | Static_Bool | — | Invert the power curve. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 37 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
