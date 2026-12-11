# E278 · WithinRangeFloat3

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Math/WithinRangeFloat3`
> 目录 `Engine_MaterialFunctions03/Math` · 3 入 2 出 · 14 个内部节点
> 菜单可见：true

## 1. 用途

Returns 1 if a value is within the provided range limits. 0 otherwise.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `RangeMin` | Vector3 | — |
| `RangeMax` | Vector3 | — |
| `Value` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `AnyComponentsWithinRange` | Float（任意） | Returns a vector with each components set to 1 if the component's value is within the provided range limits. 0 otherwise. |
| `AllComponentsWithinRange` | Float（任意） | Returns 1 if all components of the value vector are within the provided range. 0 otherwise. |

## 4. 内部构成

内部节点 14 个；调用了 `SplitComponents`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
