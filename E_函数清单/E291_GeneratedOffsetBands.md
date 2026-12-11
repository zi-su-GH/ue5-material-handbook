# E291 · GeneratedOffsetBands

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Procedurals/GeneratedOffsetBands`
> 目录 `Engine_MaterialFunctions03/Procedurals` · 7 入 1 出 · 19 个内部节点
> 菜单可见：true

## 1. 用途

Procedurally generates a horizontal or vertical band from the default TextureCoordinates.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Input Coordinates` | Vector2 | — | Texture Coordinates used to generate the band, the higher the UV value, the more bands. |
| `Width` | Scalar | — | The width of the band, default is .25 |
| `Sharpness` | Scalar | — | Controls the falloff of the band, 100 will be very sharp and aliased. |
| `Offset` | Scalar | — | This value will slide the band around. |
| `Direction Switch` | Static_Bool | — | Bool to set direction of the band, default is horizontal. |
| `Compare` | Scalar | — | The value the input is compared against to generate the band. Default is .5 |
| `Bands` | Scalar | — | Modifies the number of bands |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 19 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
