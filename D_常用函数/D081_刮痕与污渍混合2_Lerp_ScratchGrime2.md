# D081 · 刮痕与污渍混合2 Lerp_ScratchGrime2

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Lerp_ScratchGrime2`
> 目录 `Engine_MaterialFunctions03/Blends` · 5 入 1 出 · 10 个内部节点
> 引擎描述：Use to creat Material layers that have scratches and grime
> 入选依据：目录 Blends 全收

---

## 1. 用途

同上的第二版，参数与过渡略有差别。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Base` | Vector3 | — | `LinearInterpolate#3`.A、`Add`.A |
| `ScratchValue` | Vector3 | — | `Add`.B |
| `GrimeValue` | Vector3 | — | `Multiply`.B |
| `ScratchMask` | Scalar | — | `LinearInterpolate#3`.Alpha |
| `GrimeMask` | Scalar | — | `LinearInterpolate#5`.Alpha |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `LinearInterpolate#5` |

## 4. 内部结构

共 10 个节点：`FunctionInput` ×5、`LinearInterpolate` ×2、`FunctionOutput` ×1、`Multiply` ×1、`Add` ×1。

全部连线（上游 → 下游.引脚）：

```
`LinearInterpolate#5` → 输出 `Result`
输入 `Base` → `LinearInterpolate#3`.A
`Add` → `LinearInterpolate#3`.B
输入 `ScratchMask` → `LinearInterpolate#3`.Alpha
`LinearInterpolate#3` → `LinearInterpolate#5`.A
`Multiply` → `LinearInterpolate#5`.B
输入 `GrimeMask` → `LinearInterpolate#5`.Alpha
`LinearInterpolate#3` → `Multiply`.A
输入 `GrimeValue` → `Multiply`.B
输入 `Base` → `Add`.A
输入 `ScratchValue` → `Add`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
