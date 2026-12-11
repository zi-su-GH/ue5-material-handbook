# D032 · 解码整数为浮点 ms_PivotPainter2_UnpackIntegerAsFloat

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/ms_PivotPainter2_UnpackIntegerAsFloat`
> 目录 `Engine_MaterialFunctions02` · 1 入 1 出 · 3 个内部节点
> 引擎描述：解码 Pivot Painter 里「整数存成浮点」的数据。
> 入选依据：入度 3

---

## 1. 用途

Pivot Painter 2 配套：把打包进整数的浮点数据还原出来，读贴图里存的枢轴与方向信息。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Integer as Float` | Scalar | — | `Custom`.N |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `Result` | Float（任意） | `Custom` |

## 4. 内部结构

共 3 个节点：`FunctionOutput` ×1、`Custom` ×1、`FunctionInput` ×1。

全部连线（上游 → 下游.引脚）：

```
`Custom` → 输出 `Result`
输入 `Integer as Float` → `Custom`.N
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
