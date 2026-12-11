# E103 · TextureBomb_SingleSample

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/TextureBomb_SingleSample`
> 目录 `Engine_MaterialFunctions01/Texturing` · 5 入 4 出 · 57 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 5 个输入（`Cell Index`、`UVs`、`Offset Strength`、`TexObject`、`IsNormal?`），输出 4 个（`UVs`、`Texture Sample`、`Tangent Space Camera Vector`、`Normal Flip`），内部 57 个节点，调用了 `ParallaxOcclusionMapping`、`Sprite`、`Swizzle`。它被 1 个函数调用：`Texture_Bombing`。用途要看调用它的材质，这里不猜。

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

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `UVs` | Float（任意） | — |
| `Texture Sample` | Unknown | — |
| `Tangent Space Camera Vector` | Float（任意） | — |
| `Normal Flip` | Float（任意） | This contains the flipping factor for normal maps. XY is the flip, Z is the swizzle mask. Only used for Parallax Occlusion Mapping |

## 4. 内部构成

内部节点 57 个；调用了 `ParallaxOcclusionMapping`、`Sprite`、`Swizzle`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
