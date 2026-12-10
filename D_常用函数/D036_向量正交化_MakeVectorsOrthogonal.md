# D036 · 向量正交化 MakeVectorsOrthogonal

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/MakeVectorsOrthogonal`
> 目录 `Engine_MaterialFunctions02/Math` · 3 入 3 出 · 14 个内部节点
> 引擎描述：Makes vectors orthagonal by using the cross product of the vectors.
> 入选依据：入度 7

---

## 1. 用途

用叉积把一组向量修正成互相垂直。法线空间、切线空间重建。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Vector1` | Vector3 | — | `Normalize#0`.VectorInput |
| `Vector2` | Vector3 | — | `Normalize#2`.VectorInput |
| `Vector3` | Vector3 | — | `Normalize#9`.VectorInput |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Vector1` | `CrossProduct#8` |
| `Vector2` | `CrossProduct#10` |
| `Vector3` | `CrossProduct#12` |

## 4. 内部结构

共 14 个节点：`CrossProduct` ×5、`FunctionOutput` ×3、`FunctionInput` ×3、`Normalize` ×3。

全部连线（上游 → 下游.引脚）：

```
`CrossProduct#8` → 输出 `Vector1`
`Normalize#9` → `CrossProduct#0`.A
`Normalize#0` → `CrossProduct#0`.B
输入 `Vector1` → `Normalize#0`.VectorInput
输入 `Vector2` → `Normalize#2`.VectorInput
`CrossProduct#10` → 输出 `Vector2`
`CrossProduct#12` → 输出 `Vector3`
输入 `Vector3` → `Normalize#9`.VectorInput
`Normalize#0` → `CrossProduct#6`.A
`Normalize#2` → `CrossProduct#6`.B
`CrossProduct#0` → `CrossProduct#8`.A
`CrossProduct#6` → `CrossProduct#8`.B
`CrossProduct#6` → `CrossProduct#10`.A
`CrossProduct#8` → `CrossProduct#10`.B
`CrossProduct#8` → `CrossProduct#12`.A
`CrossProduct#10` → `CrossProduct#12`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
