# D050 · 批量拼接 AppendMany

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/AppendMany`
> 目录 `Engine_MaterialFunctions02/Utility` · 4 入 3 出 · 10 个内部节点
> 引擎描述：一个节点快速拼接最多 4 个标量。
> 入选依据：入度 2

---

## 1. 用途

一次把最多四个标量拼成一个向量，省掉串接多个 `AppendVector`。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `R` | Scalar | — | `AppendVector#2`.A |
| `G` | Scalar | — | `AppendVector#2`.B |
| `B` | Scalar | — | `AppendVector#5`.B |
| `A` | Scalar | — | `AppendVector#8`.B |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `RG` | Float（任意） | `AppendVector#2` |
| `RGB` | Float（任意） | `AppendVector#5` |
| `RGBA` | Float（任意） | `AppendVector#8` |

## 4. 内部结构

共 10 个节点：`FunctionInput` ×4、`FunctionOutput` ×3、`AppendVector` ×3。

全部连线（上游 → 下游.引脚）：

```
`AppendVector#2` → 输出 `RG`
输入 `R` → `AppendVector#2`.A
输入 `G` → `AppendVector#2`.B
`AppendVector#2` → `AppendVector#5`.A
输入 `B` → `AppendVector#5`.B
`AppendVector#5` → `AppendVector#8`.A
输入 `A` → `AppendVector#8`.B
`AppendVector#5` → 输出 `RGB`
`AppendVector#8` → 输出 `RGBA`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
