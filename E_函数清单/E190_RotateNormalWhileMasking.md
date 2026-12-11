# E190 · RotateNormalWhileMasking

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Normals/RotateNormalWhileMasking`
> 目录 `Engine_MaterialFunctions02/Normals` · 3 入 1 出 · 14 个内部节点
> 菜单可见：false

## 1. 用途

This will rotate a normal toward it's slope as the greyscale input increases. This is useful for thresholding a normal map and generating a lip around the newly masked areas.

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Hp Normal` | Vector3 | — | Enter a normal texture transformed into world space. |
| `Grey Scale Mask Amount` | Scalar | — | Enter a mask value (this will control the number of rotations the normal makes. |
| `LowPolyNormal` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Normal` | Float（任意） |

## 4. 内部构成

内部节点 14 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
