# E075 · TextureDefinedSpecularShape

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Shading/TextureDefinedSpecularShape`
> 目录 `Engine_MaterialFunctions01/Shading` · 4 入 1 出 · 28 个内部节点
> 菜单可见：false

## 1. 用途

Aligns the Highlight shape to the reflected light

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `HighlightShape` | Texture2D | — | Should have clamped address and use the red channel |
| `Normal` | Vector3 | — | — |
| `SpecularIntensity` | Vector3 | — | — |
| `SpecularSharpness` | Scalar | — | Goes from 0-10 |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 28 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
