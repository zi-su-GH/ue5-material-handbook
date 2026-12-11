# E308 · ShadowPCFSample

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Shadows/ShadowPCFSample`
> 目录 `Engine_MaterialFunctions03/Shadows` · 7 入 1 出 · 60 个内部节点
> 菜单可见：false

## 1. 用途

Samples a 2x2 set of pixels using gather, and applies bilinear weighting to the result

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `AdjustedUV` | Vector2 | — |
| `In` | Texture2D | — |
| `Offset` | Vector2 | — |
| `Size` | Scalar | — |
| `Lerp` | Vector2 | — |
| `Depth` | Scalar | — |
| `SlopeBias` | Vector2 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 60 个；调用了 `AddComponents`、`MakeFloat4`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
