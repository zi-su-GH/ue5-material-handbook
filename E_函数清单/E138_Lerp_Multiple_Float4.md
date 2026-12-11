# E138 · Lerp_Multiple_Float4

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Lerp_Multiple_Float4`
> 目录 `Engine_MaterialFunctions02` · 5 入 2 出 · 23 个内部节点
> 菜单可见：true

## 1. 用途

Lerps multiple inputs based on a single value.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `1` | Vector4 | — | — |
| `2` | Vector4 | — | — |
| `3` | Vector4 | — | — |
| `4` | Vector4 | — | — |
| `A` | Scalar | — | 0-1 lerp alpha |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Lerp 3 Inputs` | Float（任意） |
| `Lerp 4 Inputs` | Float（任意） |

## 4. 内部构成

内部节点 23 个；调用了 `TimeWithSpeedVariable`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
