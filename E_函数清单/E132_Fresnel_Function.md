# E132 · Fresnel_Function

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Fresnel_Function`
> 目录 `Engine_MaterialFunctions02` · 8 入 1 出 · 22 个内部节点
> 菜单可见：true

## 1. 用途

Fresnel with more properties exposed, less instructions and a cheap alternative falloff.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Normal Vector` | Vector3 | — | — |
| `Camera Vector` | Vector3 | — | Default Value = Camera Vector |
| `Invert Fresnel` | Static_Bool | — | Default Value = False |
| `Power` | Scalar | — | This is used when cheap contrast is set to false. |
| `Use Cheap contrast` | Static_Bool | — | Default Value = False |
| `Cheap contrast dark` | Scalar | — | Black level |
| `Cheap contrast bright` | Scalar | — | Bright level |
| `Clamp Fresnel Dot Product` | Static_Bool | — | Default Value = True |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Unknown |

## 4. 内部构成

内部节点 22 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
