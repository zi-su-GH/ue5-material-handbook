# E258 · PivotAxis

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/PivotAxis`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 1 入 1 出 · 13 个内部节点
> 菜单可见：true

## 1. 用途

Creates a common pivot location on arbitrary axes. This is helpful for creating flag motion. Instead of using a single pivot point near the top of the flag, use a shared z point and unique xy location data to create a more realistic connection along the object's width. Note: this shader node only supports uniform scaling. Also, the rotate about axis axis and the pivot axis/pos should not coincide.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Pivot Axis/Pos` | Vector3 | — | Enter a number to use as your both your local axis line axis and position. If you would like to lock off your model enter on it's local z axis near its pivot enter (0,0,1). If you would like to lock of the top of the model enter your model's height in as (0,0,mod6el height). |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Pivot` | Float（任意） | This can be used as the pivot point in the rotate about axis node. |

## 4. 内部构成

内部节点 13 个；调用了 `ObjectScale`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
