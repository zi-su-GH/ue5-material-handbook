# E143 · ObjectLocalToWorldData

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/ObjectLocalToWorldData`
> 目录 `Engine_MaterialFunctions02` · 1 入 4 出 · 16 个内部节点
> 菜单可见：false

## 1. 用途

Returns object level information.

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Local Vector` | Vector3 | — | Input a vector 3 value to be transformed by the objects rotation. For example, a value of (1,0,0) will return a world space vector along the objects x-axis regardless of object orientation. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Object Pivot Location` | Float（任意） | Object pivot point in world space. |
| `Object Scale` | Float（任意） | Returns a scalar value that is equal to the objects uniform scale. |
| `Object Scale XYZ` | Float（任意） | Returns a vector value that is equal to the objects scale on the x,y and z axes. |
| `World Vector` | Float（任意） | Local vector input transformed into world space. |

## 4. 内部构成

内部节点 16 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
