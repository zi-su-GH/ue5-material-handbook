# E286 · RandomUVs

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Particles/RandomUVs`
> 目录 `Engine_MaterialFunctions03/Particles` · 1 入 1 出 · 6 个内部节点
> 菜单可见：false

## 1. 用途

Uses a DynamicParameter with U_Offset and V_Offset as parameter names to move UV coordinates around.  Set up as a uniform distribution, at spawn time only, with a 0-1 distribution per-channel.

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Coordinate Input` | Vector2 | — | Default coordinates are |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `UV out` | Float（任意） | 2-vector UV coordinates offset by DynamicParameter |

## 4. 内部构成

内部节点 6 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
