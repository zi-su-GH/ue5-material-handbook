# D080 · 刮痕与污渍混合 Lerp_ScratchGrime

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Lerp_ScratchGrime`
> 目录 `Engine_MaterialFunctions03/Blends` · 5 入 1 出 · 8 个内部节点
> 引擎描述：Use to creat Material layers that have scratches and grime
> 入选依据：目录 Blends 全收

---

## 1. 用途

材质层专用的混合：叠上划痕和污渍，带高度与对比度控制。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Base` | Vector3 | — | `LinearInterpolate#3`.A |
| `ScratchValue` | Vector3 | — | `LinearInterpolate#3`.B |
| `GrimeValue` | Vector3 | — | `LinearInterpolate#5`.B |
| `ScratchMask` | Scalar | — | `LinearInterpolate#3`.Alpha |
| `GrimeMask` | Scalar | — | `LinearInterpolate#5`.Alpha |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `LinearInterpolate#5` |

## 4. 内部结构

共 8 个节点：`FunctionInput` ×5、`LinearInterpolate` ×2、`FunctionOutput` ×1。

全部连线（上游 → 下游.引脚）：

```
`LinearInterpolate#5` → 输出 `Result`
输入 `Base` → `LinearInterpolate#3`.A
输入 `ScratchValue` → `LinearInterpolate#3`.B
输入 `ScratchMask` → `LinearInterpolate#3`.Alpha
`LinearInterpolate#3` → `LinearInterpolate#5`.A
输入 `GrimeValue` → `LinearInterpolate#5`.B
输入 `GrimeMask` → `LinearInterpolate#5`.Alpha
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
