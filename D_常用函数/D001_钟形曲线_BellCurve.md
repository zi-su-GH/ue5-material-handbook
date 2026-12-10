# D001 · 钟形曲线 BellCurve

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/BellCurve`
> 目录 `Engine_MaterialFunctions01/Gradient` · 1 入 2 出 · 16 个内部节点
> 引擎描述：Gives a Bell Curve also known as a Normal Distribution
> 入选依据：目录 Gradient 全收

---

## 1. 用途

输出正态分布形状的曲线，中心 1、两端趋 0。做柔和的光斑、圆形衰减、概率分布遮罩。两个输出分别是曲线本身和它的反相。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `x` | Scalar | — | `Multiply#6`.A、`Multiply#6`.B、`Multiply#8`.A | The input to map to the curve |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `0-1` | `Power#2` | Takes input on x from -1 to 1 and Returns values of 0-1 |
| `Standard` | `Divide` | Takes input on x from -pi to pi and Returns values scaled so the 2d area of the curve equals 1. |

## 4. 内部结构

共 16 个节点：`Multiply` ×5、`FunctionOutput` ×2、`Constant` ×2、`Power` ×2、`MaterialFunctionCall` ×2、`FunctionInput` ×1、`Divide` ×1、`SquareRoot` ×1。

关键参数：`Constant` = e；`Constant` = 2。

内部调用：`Pi`。

全部连线（上游 → 下游.引脚）：

```
`Power#2` → 输出 `0-1`
常量 e → `Power#2`.Base
`Multiply#5` → `Power#2`.Exp
`Multiply#8` → `Multiply#4`.A
`Multiply#8` → `Multiply#4`.B
`Multiply#4` → `Multiply#5`.A
`Divide` → 输出 `Standard`
输入 `x` → `Multiply#6`.A
输入 `x` → `Multiply#6`.B
`Multiply#6` → `Multiply#7`.A
常量 e → `Power#3`.Base
`Multiply#7` → `Power#3`.Exp
`Power#3` → `Divide`.A
`SquareRoot` → `Divide`.B
常量 2 → `MaterialFunctionCall#6`.Multiplier
`MaterialFunctionCall#6` → `SquareRoot`
输入 `x` → `Multiply#8`.A
`MaterialFunctionCall#5` → `Multiply#8`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
