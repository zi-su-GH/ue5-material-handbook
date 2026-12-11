# E265 · Sprite_TearDrop

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/Sprite_TearDrop`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 9 入 4 出 · 102 个内部节点
> 菜单可见：true

## 1. 用途

Stretch a particle out along the velocity vector when it's velocity is perpendicular to the view vector.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Min Tear Drop Width` | Scalar | — | The tail end of the sprite will shrink by this percentage when it's traveling perpendicular to the view and traveling at the maximum speed. |
| `Max Stretch Factor` | Scalar | — | The tail end of the sprite will elongate by this percentage when it's traveling perpendicular to the view and traveling at the maximum speed. |
| `Minimum Speed` | Scalar | — | The particle must go this fast before beginning to warp along the velocity vector. |
| `Max Speed` | Scalar | — | After reaching the minimum speed, the particle will start to warp until this speed is reached (in addition to the minimum speed). |
| `Particle Position` | Vector3 | — | — |
| `Particle Direction` | Vector3 | — | — |
| `Particle Size` | Vector2 | — | — |
| `Particle Speed` | Scalar | — | — |
| `UV Add` | Vector2 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Opacity Mask` | Float（任意） |
| `World Space Normals` | Float（任意） |
| `World Position Offset` | Float（任意） |
| `Texture Coordinates` | Float（任意） |

## 4. 内部构成

内部节点 102 个；调用了 `BreakOutFloat2Components`、`SafeNormalize`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
