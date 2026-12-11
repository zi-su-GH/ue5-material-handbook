# E010 · DespillManual

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Chromakeying/DespillManual`
> 目录 `Engine_MaterialFunctions01/Chromakeying` · 8 入 1 出 · 29 个内部节点
> 菜单可见：false

## 1. 用途

Manual despill function

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Image Color` | Vector3 | — | The input image to apply despill on |
| `KeyedColor` | Vector3 | — | — |
| `Despill Minimum` | Scalar | — | — |
| `Despill Divisor` | Scalar | — | Soften despill effect |
| `Despill Amount` | Scalar | — | — |
| `Sky Color` | Vector3 | — | — |
| `Sky Intensity` | Scalar | — | Fake sky bounce fill color |
| `Raw Comparison` | Vector3 | — | Image comparison with key color |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 29 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
