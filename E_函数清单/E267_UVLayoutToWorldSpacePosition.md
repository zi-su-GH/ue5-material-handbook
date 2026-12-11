# E267 · UVLayoutToWorldSpacePosition

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/UVLayoutToWorldSpacePosition`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 1 入 1 出 · 18 个内部节点
> 菜单可见：true

## 1. 用途

Use in the world position offset input to visual uv coordinates in 3D.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture Coordinate` | Vector2 | — | Insert a uv coordinate to view in 3d space. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `World Positon` | Float（任意） |

## 4. 内部构成

内部节点 18 个；调用了 `BreakOutFloat2Components`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
