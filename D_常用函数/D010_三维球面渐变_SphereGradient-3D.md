# D010 · 三维球面渐变 SphereGradient-3D

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/SphereGradient-3D`
> 目录 `Engine_MaterialFunctions01/Gradient` · 6 入 3 出 · 82 个内部节点
> 引擎描述：Generates a gradient representing the depth of a shere centered on the desired point.
> 入选依据：目录 Gradient 全收

---

## 1. 用途

按三维向量算球面深度，用于世界空间的球体。做球形光源、护盾的球面衰减。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Location` | Vector3 | — | — |
| `Offset` | Vector3 | — | — |
| `Radius` | Scalar | — | — |
| `Calculate Camera Inside` | Static_Bool | — | Extra calculations need to be done to calculate sphere intersection when the camera is inside and use real world depths for intersection. |
| `Depth Biased Alpha` | Static_Bool | — | Extra calculations need to be done to calculate sphere intersection when the camera is inside, so enable only when needed. |
| `FadeDistance` | Scalar | — | Extra calculations need to be done to calculate sphere intersection when the camera is inside, so enable only when needed. |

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
