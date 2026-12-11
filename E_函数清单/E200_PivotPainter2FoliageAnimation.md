# E200 · PivotPainter2FoliageAnimation

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/PivotPainter2FoliageAnimation`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 22 入 6 出 · 139 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 22 个输入（`Enable`、`Pivot Painter Texture Coordinate`、`Enable Normal Rotation`、`Texture Dimensions To Gather Parent UVs`、`Wind Gust Offset`、`Wind Gust Angle Rotation` 等），输出 6 个（`Parent Index Integer`、`World Position Offset`、`Parent UVs`、`Rotated World Space Pixel Normal`、`Final World Position`、`Advanced - Rotation Angle Animation`），内部 139 个节点，调用了 `BreakOutFloat2Components`、`FixRotateAboutAxisNormals`、`ObjectScale`、`ms_PivotPainter2_Decode8BitAlphaAxisExtent`、`ms_PivotPainter2_DecodeAxisVector` 等。它被 1 个函数调用：`PivotPainter2FoliageShader`。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Enable` | Static_Bool | — | Defaults to true and outputs the correct World Position Offset and Rotated Normal. |
| `Pivot Painter Texture Coordinate` | Vector2 | — | Defaults To UV 1. |
| `Enable Normal Rotation` | Static_Bool | — | Defaults to true. |
| `Texture Dimensions To Gather Parent UVs` | Vector2 | — | Use the "Texture Property" node with the texture size option selected from the drop down. |
| `Wind Gust Offset` | Scalar | — | — |
| `Wind Gust Angle Rotation` | Scalar | — | — |
| `Motion Dampening Falloff Radius` | Scalar | — | — |
| `Wind Speed Down Wind Vector` | Scalar | — | — |
| `Optional - world space pixel normal` | Vector3 | — | — |
| `Layer Mask` | Scalar | — | Enter a black and white value. Grayscale values will produce incorrect results. |
| `Wind Shelter Settings` | Vector2 | — | Bias and scale to the results of a dot product between the wind vector and the element axis vector. The defaults make sure that the wind fully affects branches facing the wind while leaving the other branches unaffected. |
| `Advanced - Parent Rotation Angle Influence` | Scalar | — | — |
| `Random Rotation Texture Sample Scale` | Scalar | — | — |
| `Random Rotation Influence` | Scalar | — | — |
| `Wind Direction` | Vector3 | — | — |
| `Wind Direction Y Axis` | Vector3 | — | — |
| `Position And Index Texture` | Texture2D | — | — |
| `X-axis and X-Extent Texture` | Texture2D | — | — |
| `Wind Gust World Scale` | Scalar | — | — |
| `Wind Speed Horizontal Speed` | Scalar | — | — |
| `Optional - Wind Turbulence and Gust Mag` | Texture2D | — | — |
| `Use Wind Shelter Settings` | Static_Bool | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Parent Index Integer` | Float（任意） |
| `World Position Offset` | Unknown |
| `Parent UVs` | Float（任意） |
| `Rotated World Space Pixel Normal` | Unknown |
| `Final World Position` | Float（任意） |
| `Advanced - Rotation Angle Animation` | Unknown |

## 4. 内部构成

内部节点 139 个；调用了 `BreakOutFloat2Components`、`FixRotateAboutAxisNormals`、`ObjectScale`、`ms_PivotPainter2_Decode8BitAlphaAxisExtent`、`ms_PivotPainter2_DecodeAxisVector`、`ms_PivotPainter2_DecodePostion`、`ms_PivotPainter2_ReturnParentTextureInfo`、`ms_PivotPainter2_UnpackIntegerAsFloat`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
