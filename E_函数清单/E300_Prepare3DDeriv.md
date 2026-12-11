# E300 · Prepare3DDeriv

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Procedurals/Prepare3DDeriv`
> 目录 `Engine_MaterialFunctions03/Procedurals` · 2 入 4 出 · 18 个内部节点
> 菜单可见：true

## 1. 用途

Uses positions offset in a tetrahedral pattern to compute 3D derivatives. Evaluate the same 3D function at each offset position produced by this function, then feed the resulting values into Compute3DDeriv.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Position` | Vector3 | — | Position to compute derivative |
| `Tetrahedral Offset` | Scalar | — | Small offset distance to apply from original Position. Default offset (0.0001) should be fine unless using on very small or large scale positions. If changed, plug the same value into Prepare3DDeriv and Compute3DDeriv. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Offset1` | Float（任意） | First offset position for computing 3D derivatives. |
| `Offset2` | Float（任意） | Second offset position for computing 3D derivatives. |
| `Offset3` | Float（任意） | Third offset position for computing 3D derivatives. |
| `Offset4` | Float（任意） | Fourth offset position for computing 3D derivatives. |

## 4. 内部构成

内部节点 18 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
