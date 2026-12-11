# E026 · InteriorCubemap

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Cubemaps/InteriorCubemap`
> 目录 `Engine_MaterialFunctions01/Cubemaps` · 3 入 1 出 · 50 个内部节点
> 菜单可见：true

## 1. 用途

Interior Cubemap conforms a cubemap to be in the form of a box shape inset from the surface UVs. It is useful for giving parallax to rooms visible through windows on city buildings.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `UVs` | Vector2 | — |
| `Tiling` | Vector2 | — |
| `Randomize Rotation` | Static_Bool | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `UVW` | Unknown |

## 4. 内部构成

内部节点 50 个；调用了 `BreakOutFloat2Components`、`BreakOutFloat3Components`、`MakeFloat3`、`Swizzle`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
