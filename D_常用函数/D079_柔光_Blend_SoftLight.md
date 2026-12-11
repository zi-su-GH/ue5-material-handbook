# D079 · 柔光 Blend_SoftLight

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_SoftLight`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 33 个内部节点
> 引擎描述：Softer version of Overlay, solid white or black as blend will not result in solid color.
> 入选依据：目录 Blends 全收

---

## 1. 用途

Overlay 的柔和版，对比变化温和。做微妙的光影调整。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Blend` | Vector3 | — | `Multiply#8`.A、`Multiply#6`.A、`ComponentMask#7` 等 5 处 | Blend texture input |
| `Base` | Vector3 | — | `Multiply#9`.A、`OneMinus#6`、`Multiply#0`.A | Base texture input |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `AppendVector#2` | Emulates Photoshop's Overlay blend.  The order of inputs does change the result. |

## 4. 内部结构

共 33 个节点：`ComponentMask` ×9、`Multiply` ×6、`OneMinus` ×5、`If` ×3、`Constant` ×3、`AppendVector` ×2、`FunctionInput` ×2、`TextureSample` ×2、`FunctionOutput` ×1。

关键参数：`Constant` = 2 ×2；`Constant` = 0.5。

纹理采样节点 2 个。

连线 45 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
