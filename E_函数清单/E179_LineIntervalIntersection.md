# E179 · LineIntervalIntersection

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/LineIntervalIntersection`
> 目录 `Engine_MaterialFunctions02/Math` · 6 入 3 出 · 20 个内部节点
> 菜单可见：true

## 1. 用途

Returns the point of intersection for two lines. The X value for the endpoints of both lines must match. A Y value will be calculated from the interval.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Line1 - A.y` | Scalar | — | The Y value of point A on the first line |
| `Line1 - B.y` | Scalar | — | The Y value of point B on the first line |
| `Line2 - A.y` | Scalar | — | The Y value of point A on the second line |
| `Line2 - B.y` | Scalar | — | The Y value of point B on the second line |
| `A.x` | Scalar | — | The x value of both A points to sample from. In most cases leave at 0. |
| `B.x` | Scalar | — | The x value of both B points to sample from. In most cases leave at 1. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `xy` | Float（任意） |
| `x` | Float（任意） |
| `y` | Float（任意） |

## 4. 内部构成

内部节点 20 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
