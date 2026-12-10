# D051 · 角度校正法线混合 BlendAngleCorrectedNormals

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/BlendAngleCorrectedNormals`
> 目录 `Engine_MaterialFunctions02/Utility` · 2 入 1 出 · 16 个内部节点
> 引擎描述：Corrects the normal direction of normal map that is overlayed on other normal maps. (Typically this would be a detail map.)
> 入选依据：入度 8

---

## 1. 用途

混合两张法线贴图并校正方向，避免简单相加导致的法线偏斜。做贴花叠在表面上。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `BaseNormal` | Vector3 | — | `ComponentMask#6`、`ComponentMask#7` | — |
| `AdditionalNormal` | Vector3 | — | `ComponentMask#8`、`ComponentMask#9` | Insert a tiling normal map or other normal map to blend with the base normal. |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `Normalize` |

## 4. 内部结构

共 16 个节点：`ComponentMask` ×4、`Multiply` ×3、`FunctionInput` ×2、`AppendVector` ×2、`FunctionOutput` ×1、`Add` ×1、`DotProduct` ×1、`Subtract` ×1、`Normalize` ×1。

全部连线（上游 → 下游.引脚）：

```
`Normalize` → 输出 `Result`
输入 `BaseNormal` → `ComponentMask#6`
输入 `BaseNormal` → `ComponentMask#7`
输入 `AdditionalNormal` → `ComponentMask#8`
输入 `AdditionalNormal` → `ComponentMask#9`
`ComponentMask#7` → `Add`.A
`ComponentMask#6` → `AppendVector#2`.A
`Add` → `AppendVector#2`.B
`AppendVector#2` → `DotProduct`.A
`AppendVector#3` → `DotProduct`.B
`Multiply#0` → `AppendVector#3`.A
`ComponentMask#9` → `AppendVector#3`.B
`ComponentMask#8` → `Multiply#0`.A
`Add` → `Multiply#1`.A
`AppendVector#3` → `Multiply#1`.B
`AppendVector#2` → `Multiply#2`.A
`DotProduct` → `Multiply#2`.B
`Multiply#2` → `Subtract`.A
`Multiply#1` → `Subtract`.B
`Subtract` → `Normalize`.VectorInput
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
