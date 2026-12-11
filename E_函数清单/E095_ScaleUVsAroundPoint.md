# E095 · ScaleUVsAroundPoint

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ScaleUVsAroundPoint`
> 目录 `Engine_MaterialFunctions01/Texturing` · 3 入 2 出 · 20 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 3 个输入（`Offset XY Texturesize Z`、`Texture Scale`、`UVs`），输出 2 个（`UVs`、`0-1 mask`），内部 20 个节点，调用了 `BreakOutFloat2Components`。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Offset XY Texturesize Z` | Vector3 | — | X and Y should specify the desired center of scaling in pixels. Z should be the texture size in pixels (ie, 1024).  Currently only supports square textures! |
| `Texture Scale` | Vector2 | — | Scale factor. Default = 1 |
| `UVs` | Vector2 | — | UVs. Only need to plug in if you want a different UV channel. |

## 3. 输出引脚（实读）

| 引脚 |
|---|
| `UVs` |
| `0-1 mask` |

## 4. 内部构成

内部节点 20 个；调用了 `BreakOutFloat2Components`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
