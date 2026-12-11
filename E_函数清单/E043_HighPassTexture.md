# E043 · HighPassTexture

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/HighPassTexture`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 5 入 2 出 · 43 个内部节点
> 菜单可见：true

## 1. 用途

Performs a high pass type operation on an input texture object. This filters out low frequency information.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture Object` | Texture2D | — | — |
| `UVs` | Vector2 | — | — |
| `Contrast` | Scalar | — | — |
| `Highpass Offset` | Scalar | — | The width of the highpass offset, in texels. |
| `High Quality` | Static_Bool | — | When set to true, performs 8 sample instead of 4 to perform an average. Set to False by default. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Result No Contrast` | Float（任意） | The high pass result. |
| `Result` | Float（任意） | The high pass result. |

## 4. 内部构成

内部节点 43 个；调用了 `BlurSampleOffsets`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
