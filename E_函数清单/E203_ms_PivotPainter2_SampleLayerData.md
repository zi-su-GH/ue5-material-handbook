# E203 · ms_PivotPainter2_SampleLayerData

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_SampleLayerData`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 3 入 5 出 · 19 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 3 个输入（`UVs`、`Current Index (ParentUVs)`、`Texture resolution (ParentUVs)`），输出 5 个（`Position and Parent Index`、`X axis vector and X extent`、`Parent Index`、`Parent UVs`、`Is Child?`），内部 19 个节点，调用了 `ms_PivotPainter2_Decode8BitAlphaAxisExtent`、`ms_PivotPainter2_DecodeAxisVector`、`ms_PivotPainter2_DecodePostion`、`ms_PivotPainter2_ReturnParentTextureInfo`、`ms_PivotPainter2_UnpackIntegerAsFloat`。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `UVs` | Vector2 | — |
| `Current Index (ParentUVs)` | Scalar | — |
| `Texture resolution (ParentUVs)` | Vector2 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Position and Parent Index` | Float（任意） |
| `X axis vector and X extent` | Float（任意） |
| `Parent Index` | Float（任意） |
| `Parent UVs` | Float（任意） |
| `Is Child?` | Float（任意） |

## 4. 内部构成

内部节点 19 个；调用了 `ms_PivotPainter2_Decode8BitAlphaAxisExtent`、`ms_PivotPainter2_DecodeAxisVector`、`ms_PivotPainter2_DecodePostion`、`ms_PivotPainter2_ReturnParentTextureInfo`、`ms_PivotPainter2_UnpackIntegerAsFloat`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
