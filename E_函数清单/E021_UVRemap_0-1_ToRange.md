# E021 · UVRemap_0-1_ToRange

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Coordinates/UVRemap_0-1_ToRange`
> 目录 `Engine_MaterialFunctions01/Coordinates` · 2 入 4 出 · 20 个内部节点
> 菜单可见：true

## 1. 用途

Remaps UVs from 0-1 to the specified range. Useful for when you want control of range rather than tiling.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `X range Y range` | Vector4 | — | X range=R-G, Y range =B-A |
| `UVs` | Vector2 | — | Leave this input alone unless you want to change index or know the exact effect of remapping when the input range is not 0-1. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Range` | Vector4 |
| `UV` | Float（任意） |
| `x` | Float（任意） |
| `y` | Float（任意） |

## 4. 内部构成

内部节点 20 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
