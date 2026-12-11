# E053 · BoxIntersection

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Math/BoxIntersection`
> 目录 `Engine_MaterialFunctions01/Math` · 4 入 5 出 · 32 个内部节点
> 菜单可见：true

## 1. 用途

Returns Entry and Exit points for a Ray intersecting an Axis Aligned Bounding Box. If you need it to be non axis aligned then you will have to Inverse Transform the Ray Origin and Ray End into the local space of the box.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Ray Origin` | Vector3 | — |
| `Ray Direction` | Vector3 | — |
| `Box Min` | Vector3 | — |
| `Box Max` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Ray Entry Position` | Float（任意） |
| `Ray Exit Position` | Float（任意） |
| `Box Thickness` | Float（任意） |
| `T0` | Float（任意） |
| `T1` | Float（任意） |

## 4. 内部构成

内部节点 32 个；调用了 `BreakOutFloat3Components`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
