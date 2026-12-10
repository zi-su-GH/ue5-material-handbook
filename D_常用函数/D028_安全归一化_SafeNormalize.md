# D028 · 安全归一化 SafeNormalize

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/SafeNormalize`
> 目录 `Engine_MaterialFunctions02` · 2 入 2 出 · 14 个内部节点
> 引擎描述：If the input vectors length == 0 then return 0 else return the normalized vector by default. This avoids returning NAN or NULL. Optionally, one can pass in a default vector that should be used when the vector
> 入选依据：入度 10

---

## 1. 用途

长度为零时返回 0 而不是 NaN。任何可能拿到零向量的归一化都该用它。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Vector` | Vector3 | — | `DotProduct`.A、`DotProduct`.B、`Normalize`.VectorInput | — |
| `Default` | Vector3 | — | `AppendVector#1`.A | Vector to be used when the normalized vector reaches 0 in length. |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `ComponentMask#0` | — |
| `Length==0` | `ComponentMask#1` | Returns 1 if the vector's length was 0. Otherwise, this output returns 0. |

## 4. 内部结构

共 14 个节点：`Constant` ×3、`FunctionOutput` ×2、`FunctionInput` ×2、`ComponentMask` ×2、`AppendVector` ×2、`DotProduct` ×1、`If` ×1、`Normalize` ×1。

关键参数：`Constant` = 1e-06；`Constant` = 0；`Constant` = 1。

全部连线（上游 → 下游.引脚）：

```
`ComponentMask#0` → 输出 `Result`
输入 `Vector` → `DotProduct`.A
输入 `Vector` → `DotProduct`.B
`DotProduct` → `If`.A
常量 1e-06 → `If`.B
`AppendVector#0` → `If`.A > B
`AppendVector#1` → `If`.A == B
`AppendVector#1` → `If`.A < B
输入 `Vector` → `Normalize`.VectorInput
`ComponentMask#1` → 输出 `Length==0`
`If` → `ComponentMask#0`
`If` → `ComponentMask#1`
`Normalize` → `AppendVector#0`.A
常量 0 → `AppendVector#0`.B
输入 `Default` → `AppendVector#1`.A
常量 1 → `AppendVector#1`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
