# E223 · BoundingBoxBased_0-1_UVW

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/UVs/BoundingBoxBased_0-1_UVW`
> 目录 `Engine_MaterialFunctions02/UVs` · 0 入 4 出 · 10 个内部节点
> 菜单可见：true

## 1. 用途

Creates a locally aligned 0-1 value on XY and Z.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `RGB` | Float（任意） |
| `R` | Float（任意） |
| `G` | Float（任意） |
| `B` | Float（任意） |

## 4. 内部构成

内部节点 10 个；调用了 `BreakOutFloat3Components`、`ObjectLocalBounds`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
