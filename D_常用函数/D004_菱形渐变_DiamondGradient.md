# D004 · 菱形渐变 DiamondGradient

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/DiamondGradient`
> 目录 `Engine_MaterialFunctions01/Gradient` · 1 入 1 出 · 15 个内部节点
> 引擎描述：Uses UV Channel 0 to generate a Diamond Gradient
> 入选依据：目录 Gradient 全收

---

## 1. 用途

UV0 上的菱形渐变。四个角是 1，中心到边中点线性下降。做菱形光斑、装饰图案。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Falloff` | Scalar | — | `Power`.Exp | Power Exponent for the Diamond |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `DiamondGradient` | `Power` |

## 4. 内部结构

共 15 个节点：`Multiply` ×3、`OneMinus` ×2、`Abs` ×2、`Constant` ×2、`Add` ×2、`FunctionOutput` ×1、`Power` ×1、`FunctionInput` ×1、`MaterialFunctionCall` ×1。

关键参数：`Constant` = 2；`Constant` = -0.5。

内部调用：`LinearGradient`。

全部连线（上游 → 下游.引脚）：

```
`Power` → 输出 `DiamondGradient`
`Multiply#2` → `Power`.Base
输入 `Falloff` → `Power`.Exp
`OneMinus#0` → `Multiply#2`.A
`OneMinus#2` → `Multiply#2`.B
`Abs#2` → `OneMinus#2`
`Multiply#1` → `Abs#2`
`Add#2` → `Multiply#1`.A
常量 2 → `Multiply#1`.B
`MaterialFunctionCall` → `Add#2`.A
常量 -0.5 → `Add#2`.B
`Abs#0` → `OneMinus#0`
`Multiply#0` → `Abs#0`
`Add#0` → `Multiply#0`.A
常量 2 → `Multiply#0`.B
`MaterialFunctionCall` → `Add#0`.A
常量 -0.5 → `Add#0`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
