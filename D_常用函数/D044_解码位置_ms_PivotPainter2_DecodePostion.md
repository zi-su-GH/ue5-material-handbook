# D044 · 解码位置 ms_PivotPainter2_DecodePostion

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_DecodePostion`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 1 入 1 出 · 3 个内部节点
> 引擎描述：把 Pivot Painter 2.0 的局部空间位置转成世界坐标。
> 入选依据：入度 2

---

## 1. 用途

Pivot Painter 2 配套：把局部空间位置解码回世界空间。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Position RGB` | Vector3 | — | `TransformPosition` | 接含 Pivot Painter 2「Pivot Position (16-bit)」数据的贴图 RGB。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Result` | Float（任意） | `TransformPosition` | 输出每个模型枢轴点在 Pivot Painter 采集时的世界坐标。 |

## 4. 内部结构

共 3 个节点：`FunctionOutput` ×1、`FunctionInput` ×1、`TransformPosition` ×1。

全部连线（上游 → 下游.引脚）：

```
`TransformPosition` → 输出 `Result`
输入 `Position RGB` → `TransformPosition`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
