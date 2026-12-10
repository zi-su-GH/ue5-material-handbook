# D012 · 廉价对比度 CheapContrast

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/CheapContrast`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 2 入 1 出 · 10 个内部节点
> 引擎描述：Cheaply adds contrast similar to pulling in edges in Photoshops Levels tool
> 入选依据：入度 16

---

## 1. 用途

10 个节点实现的对比度调整，`Contrast` 默认 0 表示不变。D001/D002 内部用它算投影权重。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `In` | Scalar | — | `LinearInterpolate`.Alpha | — |
| `Contrast` | Scalar | — | `Add`.A、`Subtract`.B | 0 is default contrast |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `ComponentMask` |

## 4. 内部结构

共 10 个节点：`FunctionInput` ×2、`FunctionOutput` ×1、`Clamp` ×1、`ComponentMask` ×1、`MaterialFunctionCall` ×1、`OneMinus` ×1、`LinearInterpolate` ×1、`Add` ×1、`Subtract` ×1。

内部调用：`LinearGradient`。

全部连线（上游 → 下游.引脚）：

```
`ComponentMask` → 输出 `Result`
`OneMinus` → 输入 `In`.Preview
`LinearInterpolate` → `Clamp`
`Clamp` → `ComponentMask`
`MaterialFunctionCall` → `OneMinus`
`Subtract` → `LinearInterpolate`.A
`Add` → `LinearInterpolate`.B
输入 `In` → `LinearInterpolate`.Alpha
输入 `Contrast` → `Add`.A
输入 `Contrast` → `Subtract`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
