# E303 · ShadowPCF

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Shadows/ShadowPCF`
> 目录 `Engine_MaterialFunctions03/Shadows` · 9 入 5 出 · 64 个内部节点
> 菜单可见：false

## 1. 用途

Computes adjusted UV for gather, UV interpolation, and SlopeBias for PCF

> 以上是引擎写在函数资产上的原文，实读。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture` | Texture2D | — | — |
| `UV` | Vector2 | — | — |
| `PrimitiveNormal` | Vector3 | — | In shadow space |
| `Projection110` | Vector4 | — | Projection applied to 110 vector |
| `NormalClamp` | Scalar | — | — |
| `ClipPos` | Vector4 | — | In shadow space |
| `LocalPos` | Vector3 | — | In shadow space |
| `NearClip` | Scalar | — | — |
| `VertexNormal` | Vector3 | — | In shadow space |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `AdjustedUV` | — |
| `Lerp` | — |
| `SlopeBias` | — |
| `Backface` | Zero if output is backface, based on vertex normal |
| `Clip` | One if output is outside frustum |

## 4. 内部构成

内部节点 64 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
