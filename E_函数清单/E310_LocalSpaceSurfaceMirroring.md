# E310 · LocalSpaceSurfaceMirroring

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Texturing/LocalSpaceSurfaceMirroring`
> 目录 `Engine_MaterialFunctions03/Texturing` · 3 入 3 出 · 19 个内部节点
> 菜单可见：false

## 1. 用途

Generates mask results based on the local orientation of surfaces.  Useful for mirroring texture information based on the object's topology.

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `In` | Scalar | — | Biases the mask results. |
| `Use NormalMap` | Static_Bool | — | Use texture-based normals instead of surface normals. |
| `Normal Map` | Vector3 | — | Normal input for surface calculation |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Local X` | Float（任意） |
| `Local Y` | Float（任意） |
| `Local Z` | Float（任意） |

## 4. 内部构成

内部节点 19 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
