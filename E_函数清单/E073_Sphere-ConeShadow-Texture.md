# E073 · Sphere-ConeShadow-Texture

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Shading/Sphere-ConeShadow-Texture`
> 目录 `Engine_MaterialFunctions01/Shading` · 4 入 1 出 · 73 个内部节点
> 菜单可见：true

## 1. 用途

Returns the occlusion value for a pixel given a sphere at a specified position and of a specified radius. The occlusion values are read from a pre-calculated texture so this function is designed to run in realtime.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Light Vector` | Vector3 | — | SThe Vector where the directional light is coming from. Should be un-normalized if generated from point light (WorldPosition - LightPosition). |
| `Sphere Position` | Vector3 | — | The Position of the Sphere in the World. |
| `Sphere Radius` | Scalar | — | The Radius of the Sphere in World Units. |
| `Light Source Angle` | Scalar | — | This is used when using the static switch option to blend between channel packed light source textures. When using debug analytical mode, this value is a literal light source angle. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Unknown |

## 4. 内部构成

内部节点 73 个；调用了 `Spherical-Cap-Intersection`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
