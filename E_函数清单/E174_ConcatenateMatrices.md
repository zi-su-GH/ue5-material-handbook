# E174 · ConcatenateMatrices

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/ConcatenateMatrices`
> 目录 `Engine_MaterialFunctions02/Math` · 8 入 4 出 · 49 个内部节点
> 菜单可见：false

## 1. 用途

Concatenate 2 matrices

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `BasisX` | Vector4 | — |
| `BasisY` | Vector4 | — |
| `BasisZ` | Vector4 | — |
| `BasisW` | Vector4 | — |
| `BasisX2` | Vector4 | — |
| `BasisY2` | Vector4 | — |
| `BasisZ2` | Vector4 | — |
| `BasisW2` | Vector4 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `X` | Float（任意） |
| `Y` | Float（任意） |
| `Z` | Float（任意） |
| `W` | Float（任意） |

## 4. 内部构成

内部节点 49 个；调用了 `BreakOutFloat4Components`、`MakeFloat4`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
