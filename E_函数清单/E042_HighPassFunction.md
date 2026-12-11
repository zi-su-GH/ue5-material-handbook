# E042 · HighPassFunction

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/HighPassFunction`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 11 入 7 出 · 48 个内部节点
> 菜单可见：true

## 1. 用途

Performs a high pass type operation on the input functions. This filters out low frequency information. Note that you do do not have to hook up all 6 offset function inputs if you do not want full 3d sampling. If you exclude the two Z samples and set the "Number of Samples" to 4, it will be a 2D highpass on the XY plane.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Position` | Vector3 | — | — |
| `Contrast` | Scalar | — | — |
| `Highpass Offset` | Vector3 | — | — |
| `Center Sample` | Vector3 | — | — |
| `Offset Sample +X` | Vector3 | — | — |
| `Offset Sample -X` | Vector3 | — | — |
| `Offset Sample +Y` | Vector3 | — | — |
| `Offset Sample -Y` | Vector3 | — | — |
| `Offset Sample +Z` | Vector3 | — | — |
| `Offset Sample -Z` | Vector3 | — | — |
| `Number of Samples` | Scalar | — | Defaults to 6 samples to get 2 samples on each axis. If you want to skip a certain axis you can lower the number of samples to match to perform 2d or 1d highpass. For example, if you leave the two Z offsets disconnected and set this value to 4, it will do a 2D sharpen on the XY plane. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Result` | Float（任意） | The high pass result. |
| `Offset +X` | Float（任意） | — |
| `Offset -X` | Float（任意） | — |
| `Offset +Y` | Float（任意） | — |
| `Offset -Y` | Float（任意） | — |
| `Offset +Z` | Float（任意） | — |
| `Offset -Z` | Float（任意） | — |

## 4. 内部构成

内部节点 48 个；调用了 `BlurSampleOffsets`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
