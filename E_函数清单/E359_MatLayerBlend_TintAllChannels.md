# E359 · MatLayerBlend_TintAllChannels

> 路径 `/Engine/Functions/MaterialLayerFunctions/MatLayerBlend_TintAllChannels`
> 目录 `MaterialLayerFunctions` · 3 入 1 出 · 10 个内部节点
> 菜单可见：true

## 1. 用途

Simple Tinting of Base Color

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Material` | Material_Attributes | — | — |
| `Tint` | Vector3 | — | This Color Multiplies against the BaseColor of the provided Material. |
| `TintMask` | Scalar | — | Masks where the tint is applied. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Blended Material` | MaterialAttributes |

## 4. 内部构成

内部节点 10 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
