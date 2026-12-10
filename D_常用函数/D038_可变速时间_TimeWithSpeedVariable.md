# D038 · 可变速时间 TimeWithSpeedVariable

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/TimeWithSpeedVariable`
> 目录 `Engine_MaterialFunctions02/Math` · 2 入 2 出 · 7 个内部节点
> 引擎描述：Time multiplied by speed with an option to use the remainder or time itself.
> 入选依据：入度 14

---

## 1. 用途

时间乘速度，可选回绕。`Time` 节点的加强版，长跑项目必须用它避免精度下降。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Speed` | Scalar | — | `Multiply`.B |
| `Time` | Vector3 | — | `Multiply`.A |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Time` | `Multiply` |
| `Frac Time` | `Frac` |

## 4. 内部结构

共 7 个节点：`FunctionOutput` ×2、`FunctionInput` ×2、`Time` ×1、`Multiply` ×1、`Frac` ×1。

全部连线（上游 → 下游.引脚）：

```
`Multiply` → 输出 `Time`
输入 `Time` → `Multiply`.A
输入 `Speed` → `Multiply`.B
`Multiply` → `Frac`
`Frac` → 输出 `Frac Time`
`Time` → 输入 `Time`.Preview
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
