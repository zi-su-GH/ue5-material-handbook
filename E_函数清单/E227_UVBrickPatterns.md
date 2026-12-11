# E227 · UVBrickPatterns

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/UVs/UVBrickPatterns`
> 目录 `Engine_MaterialFunctions02/UVs` · 3 入 2 出 · 21 个内部节点
> 菜单可见：true

## 1. 用途

Takes coordinates and manipulates thems to form an offset grid patten much like bricks.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Float 2 Coordinates` | Vector2 | — | Enter world position channels, uvs or any other data. |
| `Offset X (True) Or Offset Y (False)` | Static_Bool | — | Enter world position channels, uvs or any other data. |
| `Offset Percentage` | Scalar | — | Amount each cell will be offset |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Frac` | Float（任意） |
| `Non-frac` | Float（任意） |

## 4. 内部构成

内部节点 21 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
