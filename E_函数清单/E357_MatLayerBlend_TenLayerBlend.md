# E357 · MatLayerBlend_TenLayerBlend

> 路径 `/Engine/Functions/MaterialLayerFunctions/MatLayerBlend_TenLayerBlend`
> 目录 `MaterialLayerFunctions` · 22 入 1 出 · 35 个内部节点
> 菜单可见：true

## 1. 用途

Fixed function blending of 10 layers.  Only uses the layers hooked up.  Compiler should optimize out unused layers.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Layer10` | Material_Attributes | — |
| `Layer10_Mask` | Scalar | — |
| `Layer9` | Material_Attributes | — |
| `Layer9_Mask` | Scalar | — |
| `Layer8` | Material_Attributes | — |
| `Layer8_Mask
` | Scalar | — |
| `Layer7` | Material_Attributes | — |
| `Layer7_Mask` | Scalar | — |
| `Layer6` | Material_Attributes | — |
| `Layer6_Mask
` | Scalar | — |
| `Layer5` | Material_Attributes | — |
| `Layer5_Mask` | Scalar | — |
| `Layer4` | Material_Attributes | — |
| `Layer4_Mask` | Scalar | — |
| `Layer3` | Material_Attributes | — |
| `Layer3_Mask` | Scalar | — |
| `Layer2` | Material_Attributes | — |
| `Layer2_Mask` | Scalar | — |
| `Layer1` | Material_Attributes | — |
| `Layer1_Mask` | Scalar | — |
| `Background` | Material_Attributes | — |
| `<BakedNormal>` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Blended Material` | Float（任意） |

## 4. 内部构成

内部节点 35 个；调用了 `MatLayerBlend_BakedNormal`、`MatLayerBlend_Standard`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
