# E172 · AngleBetweenVectors

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/AngleBetweenVectors`
> 目录 `Engine_MaterialFunctions02/Math` · 2 入 2 出 · 21 个内部节点
> 菜单可见：true

## 1. 用途

Find the angle between two normalized vectors in degrees.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Normalized V1` | Vector3 | — |
| `Normalized V2` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Angle In Degrees` | Float（任意） |
| `0-1` | Float（任意） |

## 4. 内部构成

内部节点 21 个；调用了 `SafeNormalize`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
