# E217 · RaiseBlackLevelsByPercentage

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/RaiseBlackLevelsByPercentage`
> 目录 `Engine_MaterialFunctions02/Texturing` · 2 入 1 出 · 6 个内部节点
> 菜单可见：true

## 1. 用途

Raises the black levels of an input value based on a percentage provided in the "black intensity level" parameter. Note: the image input values should range from 0-1.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Image` | Vector3 | — | — |
| `Black intensity level` | Vector3 | — | Enter 1 for unmodified black levels and 0 to raise the black levels to white. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 6 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
