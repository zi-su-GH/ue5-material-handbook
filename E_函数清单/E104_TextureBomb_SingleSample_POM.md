# E104 · TextureBomb_SingleSample_POM

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/TextureBomb_SingleSample_POM`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 2 出 · 61 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 7 个输入（`Cell Index`、`UVs`、`Offset Strength`、`TexObject`、`IsNormal?`、`HeightTex` 等），输出 2 个（`UVs`、`Texture Sample`），内部 61 个节点，调用了 `DitherTemporalAA`、`Parallax_For_Bomb`、`Swizzle`。它被 1 个函数调用：`Texture_Bombing_POM`。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Cell Index` | Vector2 | — |
| `UVs` | Vector2 | — |
| `Offset Strength` | Scalar | — |
| `TexObject` | Texture2D | — |
| `IsNormal?` | Static_Bool | — |
| `HeightTex` | Texture2D | — |
| `HeightRatio` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `UVs` | Float（任意） |
| `Texture Sample` | Unknown |

## 4. 内部构成

内部节点 61 个；调用了 `DitherTemporalAA`、`Parallax_For_Bomb`、`Swizzle`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
