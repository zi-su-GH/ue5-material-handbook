# D013 · S曲线 SCurve

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/SCurve`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 2 入 1 出 · 27 个内部节点
> 引擎描述：Applies an S curve image adjustment
> 入选依据：入度 2

---

## 1. 用途

把线性值映射成 S 形曲线，暗部更暗、亮部更亮、中间过渡平滑。调色和遮罩柔化都用。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Power` | Scalar | — | `Power#1`.Exp、`Power#3`.Exp |
| `In` | Vector3 | — | `Multiply#22`.B、`Add#9`.A |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `LinearInterpolate` |

## 4. 内部结构

共 27 个节点：`Constant` ×7、`Multiply` ×5、`Clamp` ×3、`Power` ×2、`FunctionInput` ×2、`Add` ×2、`OneMinus` ×2、`FunctionOutput` ×1、`ComponentMask` ×1、`TextureCoordinate` ×1、`LinearInterpolate` ×1。

关键参数：`Constant` = 0.5 ×3；`Constant` = 2 ×2；`Constant` = -0.5；`Constant` = 500。

全部连线（上游 → 下游.引脚）：

```
`LinearInterpolate` → 输出 `Result`
`Power#1` → `Multiply#23`.A
常量 0.5 → `Multiply#23`.B
`Clamp#5` → `Power#1`.Base
输入 `Power` → `Power#1`.Exp
`Multiply#22` → `Clamp#5`
常量 2 → `Multiply#22`.A
输入 `In` → `Multiply#22`.B
`ComponentMask` → 输入 `In`.Preview
`TextureCoordinate` → `ComponentMask`
常量 0.5 → `Add#11`.A
`Multiply#24` → `Add#11`.B
`OneMinus#5` → `Multiply#24`.A
常量 0.5 → `Multiply#24`.B
`Power#3` → `OneMinus#5`
`OneMinus#4` → `Power#3`.Base
输入 `Power` → `Power#3`.Exp
`Clamp#4` → `OneMinus#4`
`Multiply#21` → `Clamp#4`
`Add#9` → `Multiply#21`.A
常量 2 → `Multiply#21`.B
输入 `In` → `Add#9`.A
常量 -0.5 → `Add#9`.B
`OneMinus#5` → `Multiply#0`.A
常量 500 → `Multiply#0`.B
`Multiply#0` → `Clamp#0`
`Multiply#23` → `LinearInterpolate`.A
`Add#11` → `LinearInterpolate`.B
`Clamp#0` → `LinearInterpolate`.Alpha
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
