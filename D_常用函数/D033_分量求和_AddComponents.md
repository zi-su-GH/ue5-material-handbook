# D033 · 分量求和 AddComponents

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/AddComponents`
> 目录 `Engine_MaterialFunctions02/Math` · 3 入 3 出 · 21 个内部节点
> 引擎描述：Input a float 2, 3 or 4 and retrieve the sum of the component values.
> 入选依据：入度 7

---

## 1. 用途

把二/三/四通道的所有分量加起来输出单值。做亮度近似、通道合并。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `f2` | Vector2 | — | `ComponentMask#0`、`ComponentMask#2` |
| `f3` | Vector3 | — | `ComponentMask#5`、`ComponentMask#6`、`ComponentMask#8` |
| `f4` | Vector4 | — | `ComponentMask#12`、`ComponentMask#13`、`ComponentMask#14` 等 4 处 |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `f2` | `Add#0` |
| `f3` | `Add#4` |
| `f4` | `Add#10` |

## 4. 内部结构

共 21 个节点：`ComponentMask` ×9、`Add` ×6、`FunctionOutput` ×3、`FunctionInput` ×3。

全部连线（上游 → 下游.引脚）：

```
`Add#0` → 输出 `f2`
输入 `f2` → `ComponentMask#0`
输入 `f2` → `ComponentMask#2`
`ComponentMask#0` → `Add#0`.A
`ComponentMask#2` → `Add#0`.B
输入 `f3` → `ComponentMask#5`
`ComponentMask#5` → `Add#2`.A
`ComponentMask#6` → `Add#2`.B
输入 `f3` → `ComponentMask#6`
输入 `f3` → `ComponentMask#8`
`Add#2` → `Add#4`.A
`ComponentMask#8` → `Add#4`.B
`ComponentMask#12` → `Add#7`.A
`ComponentMask#13` → `Add#7`.B
输入 `f4` → `ComponentMask#12`
输入 `f4` → `ComponentMask#13`
`Add#7` → `Add#8`.A
`ComponentMask#14` → `Add#8`.B
输入 `f4` → `ComponentMask#14`
输入 `f4` → `ComponentMask#16`
`Add#8` → `Add#10`.A
`ComponentMask#16` → `Add#10`.B
`Add#4` → 输出 `f3`
`Add#10` → 输出 `f4`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
