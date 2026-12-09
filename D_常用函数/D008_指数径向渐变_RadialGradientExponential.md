# D008 · 指数径向渐变 RadialGradientExponential

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/RadialGradientExponential`
> 目录 `Engine_MaterialFunctions01/Gradient` · 5 入 1 出 · 24 个内部节点
> 引擎描述：Creates a radial gradient using the input UV coordinates and applies exponential density with specified density.
> 入选依据：目录 Gradient 全收

---

## 1. 用途

从中心往外衰减的圆形渐变，`Density` 控制衰减曲线。默认值 2.333 让边缘偏硬。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `UVs` | Vector2 | — | Position in UV space |
| `CenterPosition` | Vector2 | — | Position in UV space |
| `Radius` | Scalar | — | Radius in fraction of UV Space |
| `Density` | Scalar | — | — |
| `Invert Density` | Static_Bool | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `RadialGradientExponential` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
