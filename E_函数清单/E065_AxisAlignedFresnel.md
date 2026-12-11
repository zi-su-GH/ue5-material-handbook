# E065 · AxisAlignedFresnel

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Shading/AxisAlignedFresnel`
> 目录 `Engine_MaterialFunctions01/Shading` · 3 入 2 出 · 29 个内部节点
> 菜单可见：true

## 1. 用途

Gives a fresnel type falloff that is only perpendicular to the specified axis. Useful for fading the edges of a cylinder even when looking straight down along the axis of the cylinder.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Axis` | Vector3 | — | The axis to align to. By default this will be the local Z vector of the mesh which means it works with the vertically oriented Engine\Content cylinder meshes. |
| `Normal` | Vector3 | — | Defaults to Vertex Normal but this allows you to specify a custom normal. Normal should be in world space. |
| `Exponent` | Scalar | — | The exponent will be applied as a Power to the result. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Fresnel` | Float（任意） | The resulting fresnel with Power Exponent applied. |
| `Cylinder Thickness` | Float（任意） | This returns the value for how far a ray would travel through a cylinder, where a value of 1 equals 1 diameter of the cylinder. It does not handle end caps, only the sides of the cylinder. |

## 4. 内部构成

内部节点 29 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
