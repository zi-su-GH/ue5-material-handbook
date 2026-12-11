# E162 · MS_CanopyCreatorMeshExpansion

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/MAXScripts/MS_CanopyCreatorMeshExpansion`
> 目录 `Engine_MaterialFunctions02/MAXScripts` · 2 入 5 出 · 40 个内部节点
> 菜单可见：true

## 1. 用途

This function  widens strips of polies along the U of their UVs.  These strips shouuld be extremely thin and imported with remove degenerate triangles disabled. Useful for Hair, Grass, Cables etc.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `WorldPosition` | Vector3 | — | — |
| `Normal Map` | Vector3 | — | Adds a texture normal to the normalmap transform |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Normal` | Float（任意） | Add this result to your other WPO calculations |
| `WorldPositionOffset` | Float（任意） | Add this result to your other WPO calculations |
| `Black=Spline Thicken White=Normal` | Unknown | Effect Alpha |
| `white = knots black = everything else` | Float（任意） | Effect Alpha |
| `Branch Radius` | Float（任意） | — |

## 4. 内部构成

内部节点 40 个；调用了 `BreakOutFloat2Components`、`CreateThirdOrthogonalVector`、`TangentBasis`、`Transform3x3Matrix`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
