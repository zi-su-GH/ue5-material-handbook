# E318 · WorldCoordinate3Way

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Texturing/WorldCoordinate3Way`
> 目录 `Engine_MaterialFunctions03/Texturing` · 13 入 4 出 · 44 个内部节点
> 菜单可见：true

## 1. 用途

Takes textures and projects them in world-space onto the surface.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `XY Texture` | Texture2D | — | — |
| `XZ Texture` | Texture2D | — | — |
| `YZ Texture` | Texture2D | — | — |
| `XY Scale` | Scalar | — | Scale of XY projected texture in world units |
| `XZ Scale` | Scalar | — | Scale of XZ projected texture in world units |
| `YZ Scale` | Scalar | — | Scale of YZ projected texture in world units |
| `Blend Exponent Y Z` | Scalar | — | Sets the power for the blend between the sides. |
| `Blend Mult Y Z` | Scalar | — | Multiplies the blend between the side projections |
| `Blend Exponent X` | Scalar | — | Sets the power for the blend between the top and the sides. |
| `Blend Mult X` | Scalar | — | Multiplies the blend between the top and the sides |
| `Single Texture` | Static_Bool | — | When true, only uses the texture in the XY entry for all three projections. |
| `Normal` | Vector3 | — | Brings the normal into the blend. |
| `WorldPosition` | Vector3 | — | Optional input for altered World position coordinates |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `XYZ Output` | Float（任意） | 3 way blended texturing |
| `XY` | Vector3 | XY Plane texturing |
| `XZ` | Vector3 | XZ Plane Texturing |
| `YZ` | Vector3 | YZ Plane Texturing |

## 4. 内部构成

内部节点 44 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
