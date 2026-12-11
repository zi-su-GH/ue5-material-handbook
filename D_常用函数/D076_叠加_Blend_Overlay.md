# D076 · 叠加 Blend_Overlay

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_Overlay`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 29 个内部节点
> 引擎描述：Emulates Photoshop's overlay blend mode.  Lighter pixels will become lighter, darker will become darker.
> 入选依据：目录 Blends 全收

---

## 1. 用途

对齐 Photoshop 的叠加模式：亮的更亮、暗的更暗，对比拉大。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Blend` | Vector3 | — | `Multiply#9`.B、`OneMinus#6` | Blend texture input |
| `Base` | Vector3 | — | `Multiply#8`.A、`ComponentMask#7`、`ComponentMask#5` 等 5 处 | Base texture input |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `AppendVector#2` | Emulates Photoshop's Overlay blend.  The order of inputs does change the result. |

## 4. 内部结构

共 29 个节点：`ComponentMask` ×9、`Multiply` ×4、`If` ×3、`Constant` ×3、`OneMinus` ×3、`AppendVector` ×2、`FunctionInput` ×2、`TextureSample` ×2、`FunctionOutput` ×1。

关键参数：`Constant` = 2 ×2；`Constant` = 0.5。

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
`Multiply#9` → `ComponentMask#16`
`Multiply#8` → `Multiply#9`.A
输入 `Blend` → `Multiply#9`.B
`TextureSample#13` → 输入 `Blend`.Preview
输入 `Base` → `Multiply#8`.A
常量 2 → `Multiply#8`.B
`TextureSample#11` → 输入 `Base`.Preview
`OneMinus#5` → `ComponentMask#10`
`Multiply#7` → `OneMinus#5`
`Multiply#6` → `Multiply#7`.A
`OneMinus#6` → `Multiply#7`.B
输入 `Blend` → `OneMinus#6`
`OneMinus#0` → `Multiply#6`.A
常量 2 → `Multiply#6`.B
输入 `Base` → `ComponentMask#7`
`If#1` → `AppendVector#0`.A
`If#3` → `AppendVector#0`.B
`ComponentMask#5` → `If#3`.A
常量 0.5 → `If#3`.B
`ComponentMask#9` → `If#3`.A > B
`ComponentMask#15` → `If#3`.A < B
`Multiply#9` → `ComponentMask#15`
`OneMinus#5` → `ComponentMask#9`
输入 `Base` → `ComponentMask#5`
`ComponentMask#3` → `If#1`.A
常量 0.5 → `If#1`.B
`ComponentMask#8` → `If#1`.A > B
`ComponentMask#14` → `If#1`.A < B
`Multiply#9` → `ComponentMask#14`
`OneMinus#5` → `ComponentMask#8`
输入 `Base` → `ComponentMask#3`
输入 `Base` → `OneMinus#0`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
