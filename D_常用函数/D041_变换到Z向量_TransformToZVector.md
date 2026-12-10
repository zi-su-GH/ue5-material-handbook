# D041 · 变换到Z向量 TransformToZVector

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/TransformToZVector`
> 目录 `Engine_MaterialFunctions02/Math` · 3 入 1 出 · 10 个内部节点
> 引擎描述：This transforms a vector based on a Z vector and generated orthogonal X and Y vectors. Useful for transforming worldposition based on Hit normals etc.
> 入选依据：入度 2

---

## 1. 用途

按给定的 Z 向量重建一组基并变换，做定向投影。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Vector to Transform` | Vector3 | — | `Subtract`.A | — |
| `Z Vector` | Vector3 | — | `Normalize`.VectorInput | — |
| `Center Location` | Vector3 | — | `Subtract`.B | Center Location will be subtracted from the Transformed Vector which is useful for centering the transformed vectors around something like ObjectPosition for example. Defaults to 0. |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `MaterialFunctionCall#25` |

## 4. 内部结构

共 10 个节点：`FunctionInput` ×3、`MaterialFunctionCall` ×2、`FunctionOutput` ×1、`Constant3Vector` ×1、`Normalize` ×1、`Subtract` ×1、`WorldPosition` ×1。

关键参数：`Constant3Vector` = (1, 0, 0)。

内部调用：`CreateThirdOrthogonalVector`、`InverseTransformMatrix`。

全部连线（上游 → 下游.引脚）：

```
`MaterialFunctionCall#25` → 输出 `Result`
`WorldPosition` → 输入 `Vector to Transform`.Preview
`Subtract` → `MaterialFunctionCall#25`.VectorToTransform
`MaterialFunctionCall#26` → `MaterialFunctionCall#25`.BasisX
`MaterialFunctionCall#26` → `MaterialFunctionCall#25`.BasisY
`MaterialFunctionCall#26` → `MaterialFunctionCall#25`.BasisZ
`Normalize` → `MaterialFunctionCall#26`.Vector1
常量 (1, 0, 0) → `MaterialFunctionCall#26`.Vector2
输入 `Z Vector` → `Normalize`.VectorInput
输入 `Vector to Transform` → `Subtract`.A
输入 `Center Location` → `Subtract`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
