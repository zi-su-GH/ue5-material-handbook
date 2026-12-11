# E201 · PivotPainter2FoliageShader

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/PivotPainter2FoliageShader`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 2 入 3 出 · 175 个内部节点
> 菜单可见：true

## 1. 用途

This material function contains texture and numeric parameters that should be altered to fit your particular asset. It is suggested that this be done at the material instance level.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Material Attributes (See Note)` | Material_Attributes | — | Please make sure that you are using tangent space normals within your material and that the use tangent space normals option is unchecked. The normals will be transformed to world space internally. |
| `Pivot Painter Texture Coordinate` | Vector2 | — | Defaults to UV Coordinate 1. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Final Material with World Space Normals` | Unknown |
| `Modified World Space Normal Component` | Float（任意） |
| `World Position Offset Component` | Float（任意） |

## 4. 内部构成

内部节点 175 个；调用了 `Lerp_Multiple_Float2`、`PivotPainter2FoliageAnimation`、`ms_PivotPainter2_CalculateMeshElementIndex`、`ms_PivotPainter2_ReturnParentTextureInfo`、`ms_PivotPainter2_UnpackIntegerAsFloat`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
