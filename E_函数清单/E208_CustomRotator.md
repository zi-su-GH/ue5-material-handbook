# E208 · CustomRotator

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/CustomRotator`
> 目录 `Engine_MaterialFunctions02/Texturing` · 3 入 1 出 · 17 个内部节点
> 菜单可见：true

## 1. 用途

Rotator with rotation center exposed and a rotation angle on 0-1 scale. A rotation angle value of 1 is equal to one full rotation.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `UVs` | Vector2 | — | Insert UVs, world coordinates or other values to rotate. |
| `Rotation Center` | Vector2 | — | Enter a number to be used as the center point of rotation. |
| `Rotation Angle (0-1)` | Scalar | — | Enter 0-1 values for rotation. A value of 1 is equal to a 360 degree turn. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Rotated Values` | Float（任意） |

## 4. 内部构成

内部节点 17 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
