# D044 · 解码位置 ms_PivotPainter2_DecodePostion

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_DecodePostion`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 1 入 1 出 · 3 个内部节点
> 引擎描述：Transforms Pivot Painter 2.0's local space position information into world position info.
> 入选依据：入度 2

---

## 1. 用途

Pivot Painter 2 配套：把局部空间位置解码回世界空间。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Position RGB` | Vector3 | — | `TransformPosition` | Insert the RGB values of a texture that contain Pivot Painter 2 “Pivot Position (16-bit)” data. |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `TransformPosition` | The output value is the world space location of each model’s pivot point position as it was captured by Pivot Painter. |

## 4. 内部结构

共 3 个节点：`FunctionOutput` ×1、`FunctionInput` ×1、`TransformPosition` ×1。

全部连线（上游 → 下游.引脚）：

```
`TransformPosition` → 输出 `Result`
输入 `Position RGB` → `TransformPosition`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
