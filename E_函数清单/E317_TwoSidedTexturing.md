# E317 · TwoSidedTexturing

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Texturing/TwoSidedTexturing`
> 目录 `Engine_MaterialFunctions03/Texturing` · 2 入 2 出 · 9 个内部节点
> 菜单可见：true

## 1. 用途

Gives independent texturing control for both sides of a two-sided material.  Will have no effect on non-two sided materials.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture Side A` | Vector3 | — | Input for first side |
| `Texture Side B` | Vector3 | — | Input for second side |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Texture Blend Output` | Float（任意） | Result |
| `Mask` | Float（任意） | Outputs only the mask, ignoring texturing |

## 4. 内部构成

内部节点 9 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
