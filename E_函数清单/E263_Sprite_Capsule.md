# E263 · Sprite_Capsule

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/Sprite_Capsule`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 14 入 7 出 · 187 个内部节点
> 菜单可见：true

## 1. 用途

The material function performs a number of functions to turn a particle sprite, or plane, into a velocity aligned capsule.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Particle Position` | Vector3 | — | — |
| `Normalized Particle Direction` | Vector3 | — | Note: the particle will disappear if the system is fed a particle direction of (0,0,0). |
| `Capsule Diameter` | Scalar | — | — |
| `Capsule Pivot Alignment` | Scalar | — | 1 will align the leading edge of the capsule to the particle position, -1 will align the trailing edge. |
| `Scale Along Velocity Vector` | Scalar | — | Note: By default, an equation using the "Scale Over Velocity Parameters" sets this value. Plugging an input into this field will allow one to manually control the scale factor. |
| `Particle Speed` | Scalar | — | — |
| `Minimum Speed` | Scalar | — | The particle must go this fast before beginning to warp along the velocity vector. |
| `Max Speed` | Scalar | — | After reaching the minimum speed, the particle will start to warp until this speed is reached (in addition to the minimum speed). This value uses the sprites size's y coordinate by default. |
| `Minimum Scale Factor` | Scalar | — | — |
| `Maximum Scale Factor` | Scalar | — | — |
| `Cap Size Multiplier` | Scalar | — | — |
| `Use Camera Offset` | Static_Bool | — | This feature pulls the cards closer to the camera. It along with PDO can better integrate the psuedo capsules into the scene. This option defaults to false. |
| `Use Advanced Features` | Static_Bool | — | This option will better recreates a capsule with a slight increase in cost. It's enabled by default. |
| `World Position to Negate` | Vector3 | — | World position must be subtracted from the World Position Offset output before being inserted into the World Position Offset pin. This input allows advanced users to override the world position value that's subtracted from the output. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Front Face Mask` | Float（任意） | The forward most edge returns a 1 whereas the receding edge returns a 0. |
| `Opacity Mask` | Float（任意） | — |
| `World Space Normals` | Float（任意） | These normals are in world space. Ensure that tangent space normals are unchecked in your material's details panel. |
| `World Position Offset` | Unknown | Note that the output of this material function subtracts world position from the results. This produces the correct results when plugged directly into world position offset. |
| `Pixel Depth Offset` | Float（任意） | — |
| `Texture Coordinates` | Float（任意） | These uvs are distorted to better represent a 3D capsule. |
| `Scale Factor` | Float（任意） | This output can be used to modulate your particles emissive value etc. |

## 4. 内部构成

内部节点 187 个；调用了 `BreakOutFloat2Components`、`LinearGradient`、`SafeNormalize`、`StretchGradient`、`Transform3x3Matrix`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
