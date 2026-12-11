# E154 · WorldAlignedNormals_HighQuality

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldAlignedNormals_HighQuality`
> 目录 `Engine_MaterialFunctions02` · 6 入 4 出 · 82 个内部节点
> 菜单可见：false

## 1. 用途

Applies normal maps to objects and correctly orients them. See WorldAlignedTexture_Complex for a more thorough implementation.  This version of world aligned normals is ~20 instructions more. The Normals are in worldspace by default. Transform them from world to tangent.

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture` | Texture2D | — | — |
| `Negative World Position Divisor` | Vector3 | — | All inputs need to be negative. For example: (-512,-256,-1024) |
| `World Position` | Vector3 | — | — |
| `Z lerp Alpha` | Scalar | — | — |
| `WorldNormal` | Vector3 | — | All inputs need to be negative. For example: (-512,-256,-1024) |
| `X lerp alpha` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `World Space Normals XYZ` | Float（任意） |
| `XY Flat Top Projection World Space Normals` | Float（任意） |
| `XY Projection World Space Normals` | Float（任意） |
| `Z Projection World Space Normals` | Float（任意） |

## 4. 内部构成

内部节点 82 个；调用了 `BreakOutFloat2Components`、`BreakOutFloat3Components`、`CheapContrast`、`CreateThirdOrthogonalVector`、`MakeFloat3`、`Transform3x3Matrix`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
