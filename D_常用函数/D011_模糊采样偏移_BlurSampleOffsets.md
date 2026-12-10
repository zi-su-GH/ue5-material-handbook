# D011 · 模糊采样偏移 BlurSampleOffsets

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/BlurSampleOffsets`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 1 入 8 出 · 25 个内部节点
> 引擎描述：Multiplies an input offset by a number of 2d vectors.
> 入选依据：入度 5

---

## 1. 用途

一次输出多个 2D 偏移向量，给模糊采样用。8 个输出对应 8 个方向的采样点，省掉手接一堆 `Add`。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `OffsetAmount` | Vector2 | — | `Multiply#110`.B、`Multiply#111`.B、`Multiply#112`.B 等 8 处 |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `0,1` | `Multiply#112` |
| `1,0` | `Multiply#110` |
| `0,-1` | `Multiply#113` |
| `-1,0` | `Multiply#111` |
| `-.5,.5` | `Multiply#116` |
| `.5,.5` | `Multiply#114` |
| `.5,-.5` | `Multiply#117` |
| `-.5,-.5` | `Multiply#115` |

## 4. 内部结构

共 25 个节点：`FunctionOutput` ×8、`Multiply` ×8、`Constant2Vector` ×8、`FunctionInput` ×1。

关键参数：`Constant2Vector` = (1.0, 0.0)；`Constant2Vector` = (-1.0, 0.0)；`Constant2Vector` = (0.0, 1.0)；`Constant2Vector` = (0.0, -1.0)；`Constant2Vector` = (0.5, 0.5)；`Constant2Vector` = (-0.5, -0.5)；`Constant2Vector` = (-0.5, 0.5)；`Constant2Vector` = (0.5, -0.5)。

全部连线（上游 → 下游.引脚）：

```
`Multiply#110` → 输出 `1,0`
常量 (1.0, 0.0) → `Multiply#110`.A
输入 `OffsetAmount` → `Multiply#110`.B
常量 (-1.0, 0.0) → `Multiply#111`.A
输入 `OffsetAmount` → `Multiply#111`.B
常量 (0.0, 1.0) → `Multiply#112`.A
输入 `OffsetAmount` → `Multiply#112`.B
常量 (0.0, -1.0) → `Multiply#113`.A
输入 `OffsetAmount` → `Multiply#113`.B
常量 (0.5, 0.5) → `Multiply#114`.A
输入 `OffsetAmount` → `Multiply#114`.B
常量 (-0.5, -0.5) → `Multiply#115`.A
输入 `OffsetAmount` → `Multiply#115`.B
常量 (-0.5, 0.5) → `Multiply#116`.A
输入 `OffsetAmount` → `Multiply#116`.B
常量 (0.5, -0.5) → `Multiply#117`.A
输入 `OffsetAmount` → `Multiply#117`.B
`Multiply#111` → 输出 `-1,0`
`Multiply#112` → 输出 `0,1`
`Multiply#113` → 输出 `0,-1`
`Multiply#114` → 输出 `.5,.5`
`Multiply#115` → 输出 `-.5,-.5`
`Multiply#116` → 输出 `-.5,.5`
`Multiply#117` → 输出 `.5,-.5`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
