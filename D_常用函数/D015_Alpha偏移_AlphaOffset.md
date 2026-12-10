# D015 · Alpha偏移 AlphaOffset

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Opacity/AlphaOffset`
> 目录 `Engine_MaterialFunctions01/Opacity` · 2 入 1 出 · 7 个内部节点
> 引擎描述：Applies an offset to alpha while keeping the range 0 to 1. Useful for blurred alphas that need to shrink.
> 入选依据：入度 3

---

## 1. 用途

给 Alpha 加一个偏移同时保持 0–1 范围。调整透明度的整体基准。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Alpha` | Scalar | — | `Subtract`.A |
| `Offset` | Scalar | — | `Subtract`.B、`OneMinus` |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `Clamp` |

## 4. 内部结构

共 7 个节点：`FunctionInput` ×2、`FunctionOutput` ×1、`Subtract` ×1、`OneMinus` ×1、`Divide` ×1、`Clamp` ×1。

全部连线（上游 → 下游.引脚）：

```
`Clamp` → 输出 `Result`
输入 `Alpha` → `Subtract`.A
输入 `Offset` → `Subtract`.B
输入 `Offset` → `OneMinus`
`Subtract` → `Divide`.A
`OneMinus` → `Divide`.B
`Divide` → `Clamp`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
