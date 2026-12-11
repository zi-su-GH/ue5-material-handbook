# E219 · ScreenAlignedUVs

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/ScreenAlignedUVs`
> 目录 `Engine_MaterialFunctions02/Texturing` · 1 入 3 出 · 26 个内部节点
> 菜单可见：true

## 1. 用途

Maps the 0-1 uv range to the screen. Don't use as UV for SceneTexture material expression

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture Dimensions` | Vector2 | — | Enter the resolution of the texture that you will be sampling if you're sampling uvs via the scaled outputs. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `X 100%, Y 100%` | Float（任意） | X and Y are scaled to fit the screen |
| `X 100%, Y Scale to Ratio` | Float（任意） | This function output outputs uvs that range from 0-1 on the X axis and the Y uvs are center scaled to maintain the images resolution. |
| `X Scale to Ratio, Y 100%` | Float（任意） | This function output outputs uvs that range from 0-1 on the Y axis and are center scaled on X to maintain the images aspect ratio. |

## 4. 内部构成

内部节点 26 个；调用了 `BreakOutFloat2Components`、`ScaleUVsByCenter`、`ScreenResolution`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
