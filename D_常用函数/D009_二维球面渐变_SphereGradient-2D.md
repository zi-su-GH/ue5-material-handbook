# D009 · 二维球面渐变 SphereGradient-2D

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/SphereGradient-2D`
> 目录 `Engine_MaterialFunctions01/Gradient` · 3 入 3 出 · 21 个内部节点
> 引擎描述：Generates a gradient representing the depth of a shere centered on the desired point.
> 入选依据：目录 Gradient 全收

---

## 1. 用途

UV 空间里模拟球面深度：中心最亮、边缘按球面法线衰减。做圆形物体的假体积感，三个输出是不同通道组合。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `UVs` | Vector2 | — | Position in UV space |
| `CenterPosition` | Vector2 | — | Position in UV space |
| `Radius` | Scalar | — | Radius in fraction of UV Space |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result 0-1` | — |
| `Result Diameter` | — |
| `Result Radius` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
