# E316 · TextureVariation_RotateUV

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Texturing/TextureVariation_RotateUV`
> 目录 `Engine_MaterialFunctions03/Texturing` · 3 入 1 出 · 14 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 3 个输入（`UVs`、`Offset`、`Vector`），输出 1 个（`Result`），内部 14 个节点，调用了 `BreakOutFloat2Components`。它被 1 个函数调用：`TextureVariation`。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `UVs` | Vector2 | — |
| `Offset` | Vector2 | — |
| `Vector` | Vector2 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 14 个；调用了 `BreakOutFloat2Components`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
