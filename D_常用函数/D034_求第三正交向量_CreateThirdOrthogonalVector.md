# D034 · 求第三正交向量 CreateThirdOrthogonalVector

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/CreateThirdOrthogonalVector`
> 目录 `Engine_MaterialFunctions02/Math` · 2 入 3 出 · 13 个内部节点
> 引擎描述：Takes two vectors and generates a third orthogonal vector from them. It also ensures that all of the vectors are orthogonal to each other.  The first vectors directon is favored over the second.
> 入选依据：入度 11

---

## 1. 用途

给两个向量算出与它们都垂直的第三个，构成正交基。法线空间重建。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Vector1` | Vector3 | — | `Normalize#14`.VectorInput |
| `Vector2` | Vector3 | — | `Normalize#5`.VectorInput |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Vector1` | `Normalize#14` |
| `Vector2` | `MaterialFunctionCall#2` |
| `Vector3` | `MaterialFunctionCall#1` |

## 4. 内部结构

共 13 个节点：`Normalize` ×4、`FunctionOutput` ×3、`FunctionInput` ×2、`CrossProduct` ×2、`MaterialFunctionCall` ×2。

内部调用：`SafeNormalize`。

全部连线（上游 → 下游.引脚）：

```
`Normalize#14` → 输出 `Vector1`
`Normalize#14` → `CrossProduct#35`.A
`Normalize#5` → `CrossProduct#35`.B
输入 `Vector1` → `Normalize#14`.VectorInput
输入 `Vector2` → `Normalize#5`.VectorInput
`CrossProduct#35` → `CrossProduct#36`.A
`Normalize#14` → `CrossProduct#36`.B
`MaterialFunctionCall#2` → 输出 `Vector2`
`MaterialFunctionCall#1` → 输出 `Vector3`
`CrossProduct#36` → `Normalize#8`.VectorInput
`CrossProduct#35` → `Normalize#9`.VectorInput
`CrossProduct#35` → `MaterialFunctionCall#1`.Vector
`CrossProduct#36` → `MaterialFunctionCall#2`.Vector
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
