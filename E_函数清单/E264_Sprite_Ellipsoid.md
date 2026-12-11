# E264 · Sprite_Ellipsoid

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/Sprite_Ellipsoid`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 12 入 3 出 · 52 个内部节点
> 菜单可见：true

## 1. 用途

The material function will align a particle, or plane, to a normalized velocity vector, and scale on that axis while maintaining it's screen-alignment. The distortion along the velocity vector disappears when the vector and the viewer's line of sight align. The module can be used to represent velocity aligned ellipsoidal shapes on quads.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Particle Position` | Vector3 | — | — |
| `Particle Direction` | Vector3 | — | — |
| `Particle Size` | Vector2 | — | — |
| `Normals` | Vector3 | — | These normals will be transformed from view space to world space. Please ensure that your normal texture's tangent space isn't rotated or skewed. |
| `Opacity Mask` | Vector3 | — | — |
| `World Position to Negate` | Vector3 | — | World position must be subtracted from the World Position Offset output before being inserted into the World Position Offset pin. This input allows advanced users to override the world position value that's subtracted from the output. |
| `Scale Along Velocity Vector` | Scalar | — | Note: By default, an equation using the "Scale Over Velocity Parameters" sets this value. Plugging an input into this field will allow one to manually control the scale factor. |
| `Particle Speed` | Scalar | — | — |
| `Minimum Speed` | Scalar | — | The particle must go this fast before beginning to warp along the velocity vector. |
| `Max Speed` | Scalar | — | After reaching the minimum speed, the particle will start to warp until this speed is reached (in addition to the minimum speed). |
| `Minimum Scale Factor` | Scalar | — | — |
| `Maximum Scale Factor` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Opacity Mask` | Vector3 | — |
| `World Space Normal` | Float（任意） | These normals are in world space. Ensure that tangent space normals are unchecked in your material's details panel. |
| `World Position Offset` | Float（任意） | — |

## 4. 内部构成

内部节点 52 个；调用了 `BreakOutFloat2Components`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
