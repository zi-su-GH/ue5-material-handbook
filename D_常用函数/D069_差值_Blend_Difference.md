# D069 · 差值 Blend_Difference

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_Difference`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 7 个内部节点
> 引擎描述：Subtracts the Blend from the Base, Abs the results to ensure the results are positive.
> 入选依据：目录 Blends 全收

---

## 1. 用途

两者相减取绝对值。做检测、反相类效果。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Base` | Vector3 | — | `Subtract`.A | Base texture input |
| `Blend` | Vector3 | — | `Subtract`.B | Blend texture input |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `Abs` | Adds the base and blend together. |

## 4. 内部结构

共 7 个节点：`FunctionInput` ×2、`TextureSample` ×2、`FunctionOutput` ×1、`Subtract` ×1、`Abs` ×1。

纹理采样节点 2 个。

全部连线（上游 → 下游.引脚）：

```
`Abs` → 输出 `Result`
`TextureSample#15` → 输入 `Base`.Preview
`TextureSample#16` → 输入 `Blend`.Preview
输入 `Base` → `Subtract`.A
输入 `Blend` → `Subtract`.B
`Subtract` → `Abs`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
