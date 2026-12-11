# E192 · ParticleSizeByPixelUnits

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Particles/ParticleSizeByPixelUnits`
> 目录 `Engine_MaterialFunctions02/Particles` · 4 入 3 出 · 55 个内部节点
> 菜单可见：true

## 1. 用途

This function replaces the vertex shader for sprite particles with screen space sprites. The particles XY dimension are interpretted as the number of pixels that the particle should span rather than the number of world space units that the particle should occupy.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Size In Pixels` | Vector2 | — | — |
| `ParticlePosition` | Vector3 | — | — |
| `ScreenSpace Pivot Offset` | Vector2 | — | — |
| `Normals (Optional)` | Vector3 | — | This is an optional input. The function will correctly transform your normals. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Normals` | Float（任意） | This will output transformed tangent space normals. |
| `World Position Offset` | Float（任意） | Takes the particles' dimensions and transforms those values into the world space positions needed to expand particles out to that number of pixels. I.e. a particle with a scale of (1,2) would appear to be 1 pixel wide by 2 pixels tall at any distance. |
| `World Position Offset With Pivot Support` | Float（任意） | — |

## 4. 内部构成

内部节点 55 个；调用了 `BreakOutFloat2Components`、`CameraDirectionVector`、`TransformToClipSpace`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
