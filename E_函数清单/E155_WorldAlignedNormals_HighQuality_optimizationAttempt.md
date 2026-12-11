# E155 · WorldAlignedNormals_HighQuality_optimizationAttempt

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldAlignedNormals_HighQuality_optimizationAttempt`
> 目录 `Engine_MaterialFunctions02` · 7 入 10 出 · 119 个内部节点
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
| `Optimize (See Comment)` | Static_Bool | — | To use this feature the UV outputs from this node must be connected to the custom uv material pins. This will move the most expensive operations out of the pixel shader and into the vertex shader which should be more cost effective in most cases. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `World Space Normals XYZ` | Float（任意） | — |
| `XY Flat Top Projection World Space Normals` | Float（任意） | — |
| `XY Projection World Space Normals` | Unknown | — |
| `Z Projection World Space Normals` | Unknown | — |
| `UV2` | Float（任意） | If the optimized version is being used this output must be plugged into custom uv 2. |
| `UV3` | Float（任意） | If the optimized version is being used this output must be plugged into custom uv 3. |
| `UV4` | Float（任意） | If the optimized version is being used this output must be plugged into custom uv 4. |
| `UV5` | Float（任意） | If the optimized version is being used this output must be plugged into custom uv 5. |
| `UV6` | Float（任意） | If the optimized version is being used this output must be plugged into custom uv 6. |
| `UV7` | Float（任意） | If the optimized version is being used this output must be plugged into custom uv 7. |

## 4. 内部构成

内部节点 119 个；调用了 `BreakOutFloat2Components`、`BreakOutFloat3Components`、`CheapContrast`、`CreateThirdOrthogonalVector`、`MakeFloat3`、`Transform3x3Matrix`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
