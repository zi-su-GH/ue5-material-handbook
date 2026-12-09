# D001 · 钟形曲线 BellCurve

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/BellCurve`
> 目录 `Engine_MaterialFunctions01/Gradient` · 1 入 2 出 · 16 个内部节点
> 引擎描述：Gives a Bell Curve also known as a Normal Distribution
> 入选依据：目录 Gradient 全收

---

## 1. 用途

输出正态分布形状的曲线，中心 1、两端趋 0。做柔和的光斑、圆形衰减、概率分布遮罩。两个输出分别是曲线本身和它的反相。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `x` | Scalar | — | The input to map to the curve |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `0-1` | Takes input on x from -1 to 1 and Returns values of 0-1 |
| `Standard` | Takes input on x from -pi to pi and Returns values scaled so the 2d area of the curve equals 1. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
