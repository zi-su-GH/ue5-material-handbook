# E355 · MatLayerBlend_StandardWithDisplacement

> 路径 `/Engine/Functions/MaterialLayerFunctions/MatLayerBlend_StandardWithDisplacement`
> 目录 `MaterialLayerFunctions` · 3 入 2 出 · 24 个内部节点
> 菜单可见：true

## 1. 用途

Blends all attributes of 2 Materials

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Base Material` | Material_Attributes | — |
| `Top Material` | Material_Attributes | — |
| `Alpha` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Blended Material` | MaterialAttributes |
| `Displacement` | Float（任意） |

## 4. 内部构成

内部节点 24 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
