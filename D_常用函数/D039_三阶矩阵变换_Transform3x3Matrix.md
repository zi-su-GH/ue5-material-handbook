# D039 · 三阶矩阵变换 Transform3x3Matrix

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/Transform3x3Matrix`
> 目录 `Engine_MaterialFunctions02/Math` · 5 入 1 出 · 13 个内部节点
> 引擎描述：Transform a vector into a new basis
> 入选依据：入度 19

---

## 1. 用途

把向量从一个基变换到另一个基，19 次被其他函数调用，是整库里最基础的工具之一。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `VectorToTransform` | Vector3 | — | The alpha can be a 1 if the vector contains a position and a 0 if the basis contains direction. |
| `BasisX` | Vector3 | — | — |
| `BasisY` | Vector3 | — | — |
| `BasisZ` | Vector3 | — | — |
| `BasisPosition` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Transformed Vector` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
