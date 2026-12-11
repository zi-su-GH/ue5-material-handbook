# E270 · Motion_4WayChaos_Normal

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/ComplexMotion/Motion_4WayChaos_Normal`
> 目录 `Engine_MaterialFunctions03/ComplexMotion` · 4 入 1 出 · 27 个内部节点
> 菜单可见：false

## 1. 用途

4-way diagonal motion, normal maps only

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Coordinates` | Vector2 | — | — |
| `Speed` | Scalar | — | — |
| `Divisor` | Scalar | — | How much to reduce the overall combined results of the 4 way add. |
| `Texture` | Texture2D | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 27 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
