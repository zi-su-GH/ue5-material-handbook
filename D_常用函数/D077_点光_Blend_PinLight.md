# D077 · 点光 Blend_PinLight

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_PinLight`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 32 个内部节点
> 引擎描述：Overlay 的柔和版；混合色取纯白或纯黑时不会得到纯色。
> 入选依据：目录 Blends 全收

---

## 1. 用途

Overlay 的柔化版，用纯白或纯黑当混合图时退化成常规叠加。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Blend` | Vector3 | — | `Multiply#8`.A、`ComponentMask#7`、`ComponentMask#5` 等 5 处 | 混合贴图输入。 |
| `Base` | Vector3 | — | `Multiply#9`.A、`Custom#1`.base、`Custom#3`.base | 底色贴图输入。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Result` | Float（任意） | `AppendVector#2` | 模拟 Photoshop 的叠加混合。输入顺序会改变结果。 |

## 4. 内部结构

共 32 个节点：`ComponentMask` ×9、`Multiply` ×4、`Constant` ×4、`If` ×3、`AppendVector` ×2、`FunctionInput` ×2、`TextureSample` ×2、`OneMinus` ×2、`Custom` ×2、`FunctionOutput` ×1、`Add` ×1。

关键参数：`Constant` = 2 ×2；`Constant` = 0.5；`Constant` = -0.5。

纹理采样节点 2 个。

连线 43 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
