# E176 · DeleteReference4x4Matrix

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/DeleteReference4x4Matrix`
> 目录 `Engine_MaterialFunctions02/Math` · 5 入 1 出 · 14 个内部节点
> 菜单可见：false

## 1. 用途

Transform a vector into a new basis

> 以上是引擎写在函数资产上的原文，实读。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `VectorToTransform` | Vector4 | — | The alpha can be a 1 if the vector contains a position and a 0 if the basis contains direction. |
| `BasisX` | Vector4 | — | — |
| `BasisY` | Vector4 | — | — |
| `BasisZ` | Vector4 | — | — |
| `BasisPosition` | Vector4 | — | — |

## 3. 输出引脚（实读）

| 引脚 |
|---|
| `Transformed Vector 4` |

## 4. 内部构成

内部节点 14 个；调用了 `BreakOutFloat4Components`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
