# E255 · GenerateASpline

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/GenerateASpline`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 6 入 5 出 · 64 个内部节点
> 菜单可见：true

## 1. 用途

Generate a Catmull-Rom spline.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `t` | Scalar | — | Spline sample position. (0-1) |
| `P0` | Vector3 | — | Tangent handle 1 |
| `P1` | Vector3 | — | Control point 1 |
| `P2` | Vector3 | — | Control point 2 |
| `P3` | Vector3 | — | Tangent Handle 2 |
| `Normal/Bi-Normal Cross product vector` | Vector3 | — | The default value is object orientation. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `UnnormalizedTangent` | Float（任意） | — |
| `T position` | Float（任意） | A world position sampled at t. |
| `T Tangent` | Float（任意） | Vector down the length of the spline. |
| `T Bi-normal` | Float（任意） | — |
| `T Normal` | Float（任意） | — |

## 4. 内部构成

内部节点 64 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
