# E082 · BrickAndTileUVs

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/BrickAndTileUVs`
> 目录 `Engine_MaterialFunctions01/Texturing` · 8 入 4 出 · 58 个内部节点
> 菜单可见：true

## 1. 用途

Bricks and Tile UVs create a semi procedural UV offset pattern useful for the creation of patterned textures.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `UV` | Vector2 | — | — |
| `Tiles X` | Scalar | — | — |
| `Tiles Y` | Scalar | — | — |
| `Tile Shift` | Scalar | — | — |
| `Texture Tiling` | Scalar | — | — |
| `Macro Tiling` | Scalar | — | — |
| `Rotate 90` | Static_Bool | — | — |
| `Pattern Distortion` | Vector2 | — | Allows you to distort the random tile edge pattern. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `DiffuseUVs` | Float（任意） |
| `MacroUVs` | Float（任意） |
| `TileUVs` | Float（任意） |
| `Macro Offsets only` | Vector2 |

## 4. 内部构成

内部节点 58 个；调用了 `Swizzle`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
