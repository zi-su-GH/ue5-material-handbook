# E152 · SteppingPannerTime

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/SteppingPannerTime`
> 目录 `Engine_MaterialFunctions02` · 4 入 1 出 · 15 个内部节点
> 菜单可见：true

## 1. 用途

Add to UV coordinates to make them jump by the "Jump Amount Per Step" value for the number of times, per scaled second, set by the "Number of Steps Per Unit of Time". This will make noise maps seem to be more random than they are.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Number of Steps Per Unit of Time` | Vector2 | — |
| `TimeSpeed` | Scalar | — |
| `Jump Amount Per Step` | Vector2 | — |
| `Time Offset` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 15 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
