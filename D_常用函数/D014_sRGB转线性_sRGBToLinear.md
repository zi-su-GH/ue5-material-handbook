# D014 · sRGB转线性 sRGBToLinear

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/sRGBToLinear`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 1 入 1 出 · 12 个内部节点
> 引擎描述：sRGB 转线性。
> 入选依据：入度 5

---

## 1. 用途

把 sRGB 编码的颜色值转成线性空间。手动控制颜色空间时用，正常贴图靠采样器类型自动处理。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `sRGB` | Scalar | — | `If`.A、`Multiply#0`.A、`Add`.A | sRGB 值。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `Linear` | Unknown | `If` |

## 4. 内部结构

共 12 个节点：`Constant` ×5、`Multiply` ×2、`FunctionOutput` ×1、`FunctionInput` ×1、`If` ×1、`Power` ×1、`Add` ×1。

关键参数：`Constant` = 0.04045；`Constant` = 2.4；`Constant` = 0.077399；`Constant` = 0.055；`Constant` = 0.947867。

全部连线（上游 → 下游.引脚）：

```
`If` → 输出 `Linear`
输入 `sRGB` → `If`.A
常量 0.04045 → `If`.B
`Power` → `If`.A > B
`Multiply#0` → `If`.A == B
`Multiply#0` → `If`.A < B
`Multiply#1` → `Power`.Base
常量 2.4 → `Power`.Exp
输入 `sRGB` → `Multiply#0`.A
常量 0.077399 → `Multiply#0`.B
输入 `sRGB` → `Add`.A
常量 0.055 → `Add`.B
`Add` → `Multiply#1`.A
常量 0.947867 → `Multiply#1`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
