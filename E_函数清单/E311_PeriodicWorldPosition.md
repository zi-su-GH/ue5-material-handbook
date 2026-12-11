# E311 · PeriodicWorldPosition

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Texturing/PeriodicWorldPosition`
> 目录 `Engine_MaterialFunctions03/Texturing` · 2 入 3 出 · 14 个内部节点
> 菜单可见：false

## 1. 用途

Convert a camera-relative position into periodic-world space position with optimal precision. The world is divided into tiles of size pow(2, Scale). The origin is defined by the tile the camera is in. Output positions are relative to this origin. Suitable as a position input for functions whose output is identical when the input is shifted by pow(2, Scale).

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Camera Relative World Position` | Vector3 | — |
| `Scale` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `XYZ` | Float（任意） |
| `XY` | Float（任意） |
| `Z` | Float（任意） |

## 4. 内部构成

内部节点 14 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
