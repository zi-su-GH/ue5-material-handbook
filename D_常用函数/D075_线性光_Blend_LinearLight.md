# D075 · 线性光 Blend_LinearLight

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_LinearLight`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 30 个内部节点
> 引擎描述：Linear version of Overlay blend mode, harsh results.
> 入选依据：目录 Blends 全收

---

## 1. 用途

Overlay 的线性版本，结果偏硬。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Blend` | Vector3 | — | `Add#2`.A、`Add#0`.B、`ComponentMask#7` 等 5 处 | Blend texture input |
| `Base` | Vector3 | — | `Add#4`.A、`Add#1`.A | Base texture input |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `AppendVector#2` | Linear version of Overlay blend mode, harsh results. |

## 4. 内部结构

共 30 个节点：`ComponentMask` ×9、`Constant` ×5、`Add` ×4、`If` ×3、`AppendVector` ×2、`Multiply` ×2、`FunctionInput` ×2、`TextureSample` ×2、`FunctionOutput` ×1。

关键参数：`Constant` = -0.25；`Constant` = 2；`Constant` = -0.125；`Constant` = 1.25；`Constant` = 0.5。

纹理采样节点 2 个。

全部连线（上游 → 下游.引脚）：

```
`AppendVector#2` → 输出 `Result`
`AppendVector#0` → `AppendVector#2`.A
`If#5` → `AppendVector#2`.B
`ComponentMask#7` → `If#5`.A
常量 0.5 → `If#5`.B
`ComponentMask#10` → `If#5`.A > B
`ComponentMask#16` → `If#5`.A < B
`Add#4` → `ComponentMask#16`
输入 `Base` → `Add#4`.A
`Multiply#18` → `Add#4`.B
常量 2 → `Multiply#18`.A
`Add#2` → `Multiply#18`.B
输入 `Blend` → `Add#2`.A
常量 -0.25 → `Add#2`.B
`TextureSample#13` → 输入 `Blend`.Preview
`TextureSample#11` → 输入 `Base`.Preview
`Add#1` → `ComponentMask#10`
输入 `Base` → `Add#1`.A
`Multiply#19` → `Add#1`.B
常量 1.25 → `Multiply#19`.A
`Add#0` → `Multiply#19`.B
常量 -0.125 → `Add#0`.A
输入 `Blend` → `Add#0`.B
输入 `Blend` → `ComponentMask#7`
`If#1` → `AppendVector#0`.A
`If#3` → `AppendVector#0`.B
`ComponentMask#5` → `If#3`.A
常量 0.5 → `If#3`.B
`ComponentMask#9` → `If#3`.A > B
`ComponentMask#15` → `If#3`.A < B
`Add#4` → `ComponentMask#15`
`Add#1` → `ComponentMask#9`
输入 `Blend` → `ComponentMask#5`
`ComponentMask#3` → `If#1`.A
常量 0.5 → `If#1`.B
`ComponentMask#8` → `If#1`.A > B
`ComponentMask#14` → `If#1`.A < B
`Add#4` → `ComponentMask#14`
`Add#1` → `ComponentMask#8`
输入 `Blend` → `ComponentMask#3`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
