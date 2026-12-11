# D064 · 风 Wind

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/Wind`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 1 入 4 出 · 12 个内部节点
> 引擎描述：分别输出风力、速度乘时间、归一化风向。
> 入选依据：入度 2

---

## 1. 用途

输出风力强度、速度等四个分量，SpeedTree 与植被风摆的接口。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `WindActor` | Vector4 | — | `ComponentMask#18`、`ComponentMask#19`、输出 `WindActor` | 有风 Actor 之后要换成它。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Normalized Wind Vector` | Float（任意） | `Normalize` | 归一化风向。 |
| `Wind Strength` | Float（任意） | `Distance` | 返回风力，即风向向量到 0 的距离。 |
| `WindSpeed` | Float（任意） | `Multiply` | 风速乘时间。 |
| `WindActor` | Vector4 | 输入 `WindActor` | 标准 WindActor 节点。 |

## 4. 内部结构

共 12 个节点：`FunctionOutput` ×4、`ComponentMask` ×2、`Multiply` ×1、`Time` ×1、`Distance` ×1、`Constant` ×1、`Normalize` ×1、`FunctionInput` ×1。

关键参数：`Constant` = 0。

全部连线（上游 → 下游.引脚）：

```
输入 `WindActor` → `ComponentMask#18`
`ComponentMask#18` → `Multiply`.A
`Time` → `Multiply`.B
`Multiply` → 输出 `WindSpeed`
输入 `WindActor` → `ComponentMask#19`
`Distance` → 输出 `Wind Strength`
`ComponentMask#19` → `Distance`.A
常量 0 → `Distance`.B
`ComponentMask#19` → `Normalize`.VectorInput
`Normalize` → 输出 `Normalized Wind Vector`
输入 `WindActor` → 输出 `WindActor`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
