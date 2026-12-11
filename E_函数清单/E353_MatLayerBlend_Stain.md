# E353 · MatLayerBlend_Stain

> 路径 `/Engine/Functions/MaterialLayerFunctions/MatLayerBlend_Stain`
> 目录 `MaterialLayerFunctions` · 4 入 1 出 · 12 个内部节点
> 菜单可见：true

## 1. 用途

Blends the top layer as a stain, only the color and roughness from the top layer are used.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Base Material` | Material_Attributes | — | — |
| `Top Material` | Material_Attributes | — | — |
| `Alpha` | Scalar | — | — |
| `StainPremultiply` | Scalar | — | Brightens the stain before applying |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Blended Material` | MaterialAttributes |

## 4. 内部构成

内部节点 12 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
