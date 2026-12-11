# E012 · DiffColorKeyerErodeSinglePass

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Chromakeying/DiffColorKeyerErodeSinglePass`
> 目录 `Engine_MaterialFunctions01/Chromakeying` · 14 入 2 出 · 32 个内部节点
> 菜单可见：true

## 1. 用途

Color difference based keyer

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `TextureExternal` | Texture_External | — |
| `IsExternalSource` | Static_Bool | — |
| `Texture2D` | Texture2D | — |
| `KeyColor` | Vector3 | — |
| `AlphaThreshold` | Scalar | — |
| `AlphaOffset` | Scalar | — |
| `WeightRed` | Scalar | — |
| `WeightBlue` | Scalar | — |
| `ClipBlack` | Scalar | — |
| `ClipWhite` | Scalar | — |
| `UnPremult` | Scalar | — |
| `ErodeAlpha` | Static_Bool | — |
| `KernalSize` | Scalar | — |
| `NumSamples` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `RGB` | Float（任意） |
| `Alpha` | Float（任意） |

## 4. 内部构成

内部节点 32 个；调用了 `DiffColorKeyer`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
