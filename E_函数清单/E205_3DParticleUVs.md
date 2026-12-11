# E205 · 3DParticleUVs

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/3DParticleUVs`
> 目录 `Engine_MaterialFunctions02/Texturing` · 3 入 1 出 · 20 个内部节点
> 菜单可见：false

## 1. 用途

Moves through a flipbook texture based on the cameras position compared to the object center.

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Number of horizontal Images` | Scalar | — | — |
| `UVs` | Vector2 | — | Default Value = UV coordinate 0 |
| `Number of texture rotations per world rotation` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Uvs` | Float（任意） |

## 4. 内部构成

内部节点 20 个；调用了 `VectorToRadialValue`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
