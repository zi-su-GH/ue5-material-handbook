# D039 · 三阶矩阵变换 Transform3x3Matrix

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/Transform3x3Matrix`
> 目录 `Engine_MaterialFunctions02/Math` · 5 入 1 出 · 13 个内部节点
> 引擎描述：Transform a vector into a new basis
> 入选依据：入度 19

---

## 1. 用途

把向量从一个基变换到另一个基，19 次被其他函数调用，是整库里最基础的工具之一。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `VectorToTransform` | Vector3 | — | `MaterialFunctionCall`.Float3 | The alpha can be a 1 if the vector contains a position and a 0 if the basis contains direction. |
| `BasisX` | Vector3 | — | `Multiply#56`.A | — |
| `BasisY` | Vector3 | — | `Multiply#58`.A | — |
| `BasisZ` | Vector3 | — | `Multiply#59`.A | — |
| `BasisPosition` | Vector3 | — | `Add#39`.B | — |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Transformed Vector` | `Add#40` |

## 4. 内部结构

共 13 个节点：`FunctionInput` ×5、`Multiply` ×3、`Add` ×3、`FunctionOutput` ×1、`MaterialFunctionCall` ×1。

内部调用：`BreakOutFloat3Components`。

全部连线（上游 → 下游.引脚）：

```
`Add#40` → 输出 `Transformed Vector`
输入 `BasisX` → `Multiply#56`.A
`MaterialFunctionCall` → `Multiply#56`.B
输入 `BasisY` → `Multiply#58`.A
`MaterialFunctionCall` → `Multiply#58`.B
输入 `BasisZ` → `Multiply#59`.A
`MaterialFunctionCall` → `Multiply#59`.B
`Multiply#56` → `Add#38`.A
`Multiply#58` → `Add#38`.B
`Multiply#59` → `Add#39`.A
输入 `BasisPosition` → `Add#39`.B
`Add#38` → `Add#40`.A
`Add#39` → `Add#40`.B
输入 `VectorToTransform` → `MaterialFunctionCall`.Float3
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
