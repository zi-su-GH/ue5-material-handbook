# E309 · CameraWorldBlend

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Texturing/CameraWorldBlend`
> 目录 `Engine_MaterialFunctions03/Texturing` · 4 入 3 出 · 31 个内部节点
> 菜单可见：true

## 1. 用途

Outputs falloff results for the 3 primary world vectors based on the camera angle.  Can be used to blend between textures based on direction the camera is looking.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Blend Power` | Scalar | — | — |
| `Use Reflection Vector` | Static_Bool | — | If TRUE, uses ReflectionVector instead of CameraVector (Material's Normal input will effect results) |
| `Use Smoothable Normals` | Static_Bool | — | If TRUE, uses ReflectionVector instead of CameraVector (Material's Normal input will effect results) |
| `Smooth Reflection Percentage` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `XY True` | Float（任意） |
| `XZ True` | Float（任意） |
| `YZ True` | Float（任意） |

## 4. 内部构成

内部节点 31 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
