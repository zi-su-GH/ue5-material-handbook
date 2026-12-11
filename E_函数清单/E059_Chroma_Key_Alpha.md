# E059 · Chroma_Key_Alpha

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Opacity/Chroma_Key_Alpha`
> 目录 `Engine_MaterialFunctions01/Opacity` · 8 入 3 出 · 29 个内部节点
> 菜单可见：true

## 1. 用途

Extracts an alpha mask from a chroma key aka green screen input image.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Image Color` | Vector3 | — | The input image to create a mask from. |
| `LumaMask` | Scalar | — | — |
| `Chroma Color` | Vector3 | — | The chroma color aka green screen color to match and remove from the input image color. |
| `Alpha Cutoff Min` | Scalar | — | The initial comparison mask will be clipped to black at this specified value. |
| `Alpha Cutoff Max` | Scalar | — | The initial comparison mask will reach full saturation or white at this level. |
| `Alpha Exponent` | Scalar | — | This applies an exponent to the comparison mask which affects how soft or hard it is. Larger number will cause the mask to have more contrast and the white area to shrink. |
| `Despill Cuttoff Max` | Scalar | — | This is the maximum level from the original alpha mask where saturation will be reached. The "Alpha Cutoff Min" parameter also applies to the despill output before this cutoff. |
| `Despill Exponent` | Scalar | — | This parameter applies an exponent to the despill mask which allows tweaking of the despill gradient sharpness. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Alpha` | Float（任意） | Returns black where the chroma key color is and white where the rest of the image is. |
| `Despill Alpha` | Float（任意） | Useful for desaturating greenscreen color or adding in a hint of ambient bloom or lighting from the new scene. |
| `Raw Comparison` | Float（任意） | Returns the absolute value of the comparison between input color and chroma color. Useful for visualizing the mask before cutoff and power parameters. |

## 4. 内部构成

内部节点 29 个；调用了 `VectorLength`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
