# E041 · DeriveHDRfromLDR

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/DeriveHDRfromLDR`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 7 入 1 出 · 22 个内部节点
> 菜单可见：true

## 1. 用途

Derive an HDR range from an LDR texture while maintaining chroma and minimizing artifacts

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `LDR Input` | Vector3 | — | Input an LDR texture or a material chain resulting in a Vector3. |
| `HDR Dynamic Range` | Scalar | — | The dynamic range of the HDR values derived from your LDR Input |
| `HDR Tint` | Vector3 | — | Tint only the HDR range of the output |
| `HDR Intensity Multiplier` | Scalar | — | A multiplier against the overall intensity of the HDR range |
| `Derive Luminance from Linear` | Static_Bool | — | This can create a softer result by deriving the Luminance from the input in Linear space instead of SRGB |
| `Desaturate Luminance` | Scalar | — | Lower this value to derive more of the HDR values from the base input rather than its' Luminance. Artistic parameter, should probably stay around 1. |
| `Derive HDR Power` | Scalar | — | Power function applied to the Luminance which is used to derive the HDR range |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `RemappedRange` | Float（任意） |

## 4. 内部构成

内部节点 22 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
