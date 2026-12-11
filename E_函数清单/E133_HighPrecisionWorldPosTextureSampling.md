# E133 · HighPrecisionWorldPosTextureSampling

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/HighPrecisionWorldPosTextureSampling`
> 目录 `Engine_MaterialFunctions02` · 4 入 2 出 · 18 个内部节点
> 菜单可见：true

## 1. 用途

Provides a world position that can be used to map textures to the world without low precision artifacts at large distances.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture Object` | Texture2D | — | — |
| `TilingSize` | Vector3 | — | Enter a single scalar value to scale all of the coordinates at once. |
| `Texture Coord U Vector` | Vector3 | — | Enter 1,0,0 to make the first uv channel X or 0,1,0 to make it Y or 0,01 to make it z |
| `Texture Coord V Vector` | Vector3 | — | Enter 1,0,0 to make the second uv channel X or 0,1,0 to make it Y or 0,01 to make it z |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Texture (F4)` | Float（任意） |
| `High Precision World Position` | Float（任意） |

## 4. 内部构成

内部节点 18 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
