# E254 · DropletParticleVertexShader

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/DropletParticleVertexShader`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 4 入 1 出 · 62 个内部节点
> 菜单可见：false

## 1. 用途

Make a camera aligned particle distort like a raindrop at different viewing angles. The X particle dimension define the sphere radius and the y particle dimension define the water drop length.

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Speed Per unit of tail distortion` | Scalar | — | Defines how much speed is nessesary to distort the particle systems tail end by one world unit. |
| `Max tail lengthing percentage` | Scalar | — | Maximum about of tail end distortion. |
| `Min speed before distortion` | Scalar | — | — |
| `Distortion lerp rate` | Scalar | — | Velocity divisor |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 62 个；调用了 `CameraDirectionVector`、`MakeVectorsOrthogonal`、`Transform3x3Matrix`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
