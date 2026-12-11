# D035 · 逆变换矩阵 InverseTransformMatrix

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/InverseTransformMatrix`
> 目录 `Engine_MaterialFunctions02/Math` · 4 入 1 出 · 10 个内部节点
> 引擎描述：把向量转换到一个新基（坐标系）下。
> 入选依据：入度 4

---

## 1. 用途

把向量从某个基变换回原基。与 `Transform3x3Matrix` 成对使用。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `VectorToTransform` | Vector3 | — | `DotProduct#10`.B、`DotProduct#11`.B、`DotProduct#12`.B |
| `BasisX` | Vector3 | — | `DotProduct#10`.A |
| `BasisY` | Vector3 | — | `DotProduct#11`.A |
| `BasisZ` | Vector3 | — | `DotProduct#12`.A |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `Transformed Vector 3` | Float（任意） | `AppendVector#8` |

## 4. 内部结构

共 10 个节点：`FunctionInput` ×4、`DotProduct` ×3、`AppendVector` ×2、`FunctionOutput` ×1。

全部连线（上游 → 下游.引脚）：

```
`AppendVector#8` → 输出 `Transformed Vector 3`
输入 `BasisX` → `DotProduct#10`.A
输入 `VectorToTransform` → `DotProduct#10`.B
`DotProduct#10` → `AppendVector#7`.A
`DotProduct#11` → `AppendVector#7`.B
输入 `BasisY` → `DotProduct#11`.A
输入 `VectorToTransform` → `DotProduct#11`.B
`AppendVector#7` → `AppendVector#8`.A
`DotProduct#12` → `AppendVector#8`.B
输入 `BasisZ` → `DotProduct#12`.A
输入 `VectorToTransform` → `DotProduct#12`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
