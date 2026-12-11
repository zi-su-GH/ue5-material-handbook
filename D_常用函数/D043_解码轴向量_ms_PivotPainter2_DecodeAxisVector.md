# D043 · 解码轴向量 ms_PivotPainter2_DecodeAxisVector

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_DecodeAxisVector`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 1 入 1 出 · 5 个内部节点
> 引擎描述：把 Pivot Painter 2.0 的局部空间向量转成世界空间向量。
> 入选依据：入度 2

---

## 1. 用途

Pivot Painter 2 配套：把局部空间向量解码回世界空间。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Axis Vector RGB` | Vector3 | — | `ConstantBiasScale` | 接 Pivot Painter 2 输出该值的贴图 RGB。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Result` | Float（任意） | `Normalize` | 输入轴向量已转换到世界空间。 |

## 4. 内部结构

共 5 个节点：`FunctionOutput` ×1、`FunctionInput` ×1、`ConstantBiasScale` ×1、`Transform` ×1、`Normalize` ×1。

全部连线（上游 → 下游.引脚）：

```
`Normalize` → 输出 `Result`
输入 `Axis Vector RGB` → `ConstantBiasScale`
`ConstantBiasScale` → `Transform`
`Transform` → `Normalize`.VectorInput
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
