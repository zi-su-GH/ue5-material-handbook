# E249 · StencilMaskCompare

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/StencilMaskCompare`
> 目录 `Engine_MaterialFunctions02/Utility` · 1 入 1 出 · 7 个内部节点
> 菜单可见：true

## 1. 用途

Compares a float to the stencil buffer. White if true - black if false.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `ID` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Result` | Unknown | 1.0 if this float aligns with the stencil buffer value and 0.0 if it does not. |

## 4. 内部构成

内部节点 7 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
