# E262 · Sprite

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/Sprite`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 5 入 2 出 · 31 个内部节点
> 菜单可见：true

## 1. 用途

Use this function within the world position offset input to align plane meshes with the screen at any location.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `XY scale` | Vector2 | — | — |
| `Center Location` | Vector3 | — | The world position of the center of the sprite |
| `0-1 UVs` | Vector2 | — | The quad should supply uvs that are mapped from the 0 to 1 uv range. |
| `OverridePivot` | Static_Bool | — | — |
| `Normals (Optional)` | Vector3 | — | This is an optional input. The function will correctly transform your normals. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `World position offset` | Unknown | Plug this into the world position offset input. Please note that world position is already subtracted from the output. |
| `Normals` | Float（任意） | This will output transformed tangent space normals. |

## 4. 内部构成

内部节点 31 个；调用了 `BreakOutFloat2Components`、`ComponentPivotLocation`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
