# D004 · 菱形渐变 DiamondGradient

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/DiamondGradient`
> 目录 `Engine_MaterialFunctions01/Gradient` · 1 入 1 出 · 15 个内部节点
> 引擎描述：Uses UV Channel 0 to generate a Diamond Gradient
> 入选依据：目录 Gradient 全收

---

## 1. 用途

UV0 上的菱形渐变。四个角是 1，中心到边中点线性下降。做菱形光斑、装饰图案。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Falloff` | Scalar | — | Power Exponent for the Diamond |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `DiamondGradient` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
