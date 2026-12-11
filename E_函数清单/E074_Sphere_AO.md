# E074 · Sphere_AO

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Shading/Sphere_AO`
> 目录 `Engine_MaterialFunctions01/Shading` · 2 入 1 出 · 15 个内部节点
> 菜单可见：true

## 1. 用途

This function can be used to calculate the Ambient Occlusion for a sphere affecting the world at any point. It is computed by getting the area of the hemisphere occluded by the occluder.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Sphere Position` | Vector3 | — | The light position to calculate light source angle for. For a directional light the light source angle is always the same. |
| `Source Radius` | Scalar | — | This is the size of the light source radius in world units. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `AO Value` | Float（任意） |

## 4. 内部构成

内部节点 15 个；调用了 `Pi`、`pythagoreanTheorum`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
