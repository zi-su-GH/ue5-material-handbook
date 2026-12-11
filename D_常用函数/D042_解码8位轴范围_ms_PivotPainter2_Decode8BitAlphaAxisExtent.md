# D042 · 解码8位轴范围 ms_PivotPainter2_Decode8BitAlphaAxisExtent

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_Decode8BitAlphaAxisExtent`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 1 入 1 出 · 4 个内部节点
> 引擎描述：把 Pivot Painter 2 的 8 位轴范围贴图数据还原到世界空间。
> 入选依据：入度 2

---

## 1. 用途

Pivot Painter 2 的配套解码：把 8 位贴图数据还原成轴范围信息。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `8 Bit Alpha Extent Value` | Scalar | — | `Multiply`.A | 接 Pivot Painter 2 的 8 位 Alpha 范围贴图分量。在 MAXScript 的 alpha 输出选项里生成。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Rescaled Extent` | Float（任意） | `Clamp` | 输出是模型从枢轴点起沿指定轴的长度，范围 8–2048，步长 8。 |

## 4. 内部结构

共 4 个节点：`FunctionOutput` ×1、`FunctionInput` ×1、`Multiply` ×1、`Clamp` ×1。

全部连线（上游 → 下游.引脚）：

```
`Clamp` → 输出 `Rescaled Extent`
输入 `8 Bit Alpha Extent Value` → `Multiply`.A
`Multiply` → `Clamp`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
