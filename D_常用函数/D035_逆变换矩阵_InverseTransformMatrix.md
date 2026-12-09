# D035 · 逆变换矩阵 InverseTransformMatrix

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/InverseTransformMatrix`
> 目录 `Engine_MaterialFunctions02/Math` · 4 入 1 出 · 10 个内部节点
> 引擎描述：Transform a vector into a new basis
> 入选依据：入度 4

---

## 1. 用途

把向量从某个基变换回原基。与 `Transform3x3Matrix` 成对使用。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `VectorToTransform` | Vector3 | — | — |
| `BasisX` | Vector3 | — | — |
| `BasisY` | Vector3 | — | — |
| `BasisZ` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Transformed Vector 3` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
