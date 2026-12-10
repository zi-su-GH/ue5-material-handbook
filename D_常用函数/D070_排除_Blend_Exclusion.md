# D070 · 排除 Blend_Exclusion

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_Exclusion`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 13 个内部节点
> 引擎描述：Halves the Blend and Base, combines them together, then partially inverts the results.
> 入选依据：目录 Blends 全收

---

## 1. 用途

类似差值但对比更弱，中点偏灰。温和的反相混合。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Base` | Vector3 | — | `Add#0`.A | Base texture input |
| `Blend` | Vector3 | — | `Add#1`.A | Blend texture input |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `Subtract` | Adds the base and blend together. |

## 4. 内部结构

共 13 个节点：`Constant` ×3、`FunctionInput` ×2、`TextureSample` ×2、`Add` ×2、`Multiply` ×2、`FunctionOutput` ×1、`Subtract` ×1。

关键参数：`Constant` = 0.5；`Constant` = -0.5；`Constant` = 2。

纹理采样节点 2 个。

全部连线（上游 → 下游.引脚）：

```
`Subtract` → 输出 `Result`
`TextureSample#15` → 输入 `Base`.Preview
`TextureSample#16` → 输入 `Blend`.Preview
输入 `Base` → `Add#0`.A
常量 -0.5 → `Add#0`.B
输入 `Blend` → `Add#1`.A
常量 -0.5 → `Add#1`.B
`Add#0` → `Multiply#0`.A
`Add#1` → `Multiply#0`.B
常量 0.5 → `Subtract`.A
`Multiply#1` → `Subtract`.B
`Multiply#0` → `Multiply#1`.A
常量 2 → `Multiply#1`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
