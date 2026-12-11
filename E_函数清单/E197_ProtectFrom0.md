# E197 · ProtectFrom0

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter/ProtectFrom0`
> 目录 `Engine_MaterialFunctions02/PivotPainter` · 1 入 4 出 · 13 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 1 个输入（`In`），输出 4 个（`RGB`、`R`、`G`、`B`），内部 13 个节点，调用了 `BreakOutFloat3Components`。它被 1 个函数调用：`PivotPainter_HierarchyData`。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `In` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `RGB` | Float（任意） |
| `R` | Unknown |
| `G` | Unknown |
| `B` | Unknown |

## 4. 内部构成

内部节点 13 个；调用了 `BreakOutFloat3Components`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
