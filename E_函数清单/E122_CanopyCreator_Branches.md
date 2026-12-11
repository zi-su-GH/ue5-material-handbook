# E122 · CanopyCreator_Branches

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/WorldPositionOffset/CanopyCreator_Branches`
> 目录 `Engine_MaterialFunctions01/WorldPositionOffset` · 12 入 3 出 · 109 个内部节点
> 菜单可见：true

## 1. 用途

This function  widens strips of polies along the U of their UVs.  These strips shouuld be extremely thin and imported with remove degenerate triangles disabled. Useful for Hair, Grass, Cables etc.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `WidthBase` | Scalar | — | — |
| `WidthTip` | Scalar | — | — |
| `WorldPosition` | Vector3 | — | — |
| `UVs for Projection` | Vector2 | — | The texture coordinate to use in the expansion of the spline. This defaults to texture coordinate 0. |
| `UVs for Thickness` | Vector2 | — | Texture coordinate to use for Thickness mapping. If projecting from U, it will use the Y component of the specified UV index for the thickness blending. |
| `UVs for texturing` | Vector2 | — | The UV channel used for texturing. This must be the same UV channel you want to have the 3d-parallax correction. |
| `Expand U or V UV Channel` | Static_Bool | — | Defaults to True (expands U) |
| `DeriveNormalZ` | Static_Bool | — | Uses DeriveNormalZ to make a perfectly round normal map. Sets the Z height to 0.62 if False (that's the average of half a sphere). If using CustomUVs, this requires a row of verts to be in the center of the mesh, otherwise it will solve z=0 for the whole surface. |
| `AdditionalNormal` | Vector3 | — | Adds a texture normal to the normalmap transform |
| `AngleCorrectedNormals` | Static_Bool | — | Uses DeriveNormalZ to make a perfectly round normal map. Requires a center tesselation vertex otherwise the vale of Z will be 0 for the entire face, causing harsh lighting. When false, Z height is set to 0.62 which approximates the average thickness of a hemisphere. |
| `FlattenPixelNormal` | Static_Bool | — | — |
| `UVs For NormalShading` | Vector2 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Normal` | Unknown | Add this result to your other WPO calculations |
| `WorldPositionOffset` | Float（任意） | Add this result to your other WPO calculations |
| `UVs with Parallax` | Float（任意） | — |

## 4. 内部构成

内部节点 109 个；调用了 `BlendAngleCorrectedNormals`、`CreateThirdOrthogonalVector`、`TangentBasis`、`Transform3x3Matrix`、`VectorLength`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
