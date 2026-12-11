# E228 · WorldPositionBehindFromDepth_experimental

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/UVs/WorldPositionBehindFromDepth_experimental`
> 目录 `Engine_MaterialFunctions02/UVs` · 1 入 1 出 · 19 个内部节点
> 菜单可见：true

## 1. 用途

This will recreate the scenes world position behind a translucent surface.

> 以上是引擎写在函数资产上的原文，实读。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Exclude WPO Offsets` | Static_Bool | — |

## 3. 输出引脚（实读）

| 引脚 |
|---|
| `Result` |

## 4. 内部构成

内部节点 19 个；调用了 `CameraDirectionVector`、`WorldPositionWithScale`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
