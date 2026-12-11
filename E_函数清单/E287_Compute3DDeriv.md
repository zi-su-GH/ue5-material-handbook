# E287 · Compute3DDeriv

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Procedurals/Compute3DDeriv`
> 目录 `Engine_MaterialFunctions03/Procedurals` · 5 入 4 出 · 22 个内部节点
> 菜单可见：true

## 1. 用途

Uses positions offset in a tetrahedral pattern to compute 3D derivatives. Use with Prepare3DDeriv.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Value1` | Vector3 | — | Value at Offset1 from Prepare3DDeriv |
| `Value2` | Vector3 | — | Value at Offset2 from Prepare3DDeriv |
| `Value3` | Vector3 | — | Value at Offset3 from Prepare3DDeriv |
| `Value4` | Vector3 | — | Value at Offset4 from Prepare3DDeriv |
| `Tetrahedral Offset` | Scalar | — | Small offset distance to apply from original Position. Default offset (0.0001) should be fine unless using on very small or large scale positions. If changed, plug the same value into Prepare3DDeriv and Compute3DDeriv. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `dx` | Float（任意） | Derivative in X direction |
| `dy` | Float（任意） | Derivative in Y direction |
| `dz` | Float（任意） | Derivative in Z direction |
| `Value` | Float（任意） | Estimated value at original position without offsets |

## 4. 内部构成

内部节点 22 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
