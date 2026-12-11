# E061 · DistanceLimitedReflections

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Reflections/DistanceLimitedReflections`
> 目录 `Engine_MaterialFunctions01/Reflections` · 3 入 2 出 · 36 个内部节点
> 菜单可见：true

## 1. 用途

Distance Limited Reflections give some parallax to cubemaps by fixing them in a point in space and performing a ray sphere intersection. Can be used to help anchor manually placed cubemaps in the world.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Cubemap` | Texture_Cube | — | — |
| `CapturePosition` | Vector3 | — | The position that the cubemap was captured from, or the place you want it to be centered in the world. |
| `Radius` | Scalar | — | The radius of the sphere used for projection. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Result` | Unknown | — |
| `Sphere Hit Mask` | Float（任意） | Rays that do not hit the sphere will write black pixels into the output color as well as this mask output. |

## 4. 内部构成

内部节点 36 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
