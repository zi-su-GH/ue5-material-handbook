# E202 · ms_PivotPainter2_CalculateMeshElementIndex

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_CalculateMeshElementIndex`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 2 入 1 出 · 10 个内部节点
> 菜单可见：true

## 1. 用途

Pulls the model elements element ID from the models uvs.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Pivot Painter UV Coordinates` | Vector2 | — | — |
| `Data Texture Dimensions` | Vector2 | — | Use the texture property node to gather the texture's dimensions |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Index` | Float（任意） |

## 4. 内部构成

内部节点 10 个；调用了 `BreakOutFloat2Components`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
