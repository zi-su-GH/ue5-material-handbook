# D040 · 变换到裁剪空间 TransformToClipSpace

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/TransformToClipSpace`
> 目录 `Engine_MaterialFunctions02/Math` · 1 入 1 出 · 7 个内部节点
> 引擎描述：Transforms a world position into clip space (render buffer uv space).
> 入选依据：入度 3

---

## 1. 用途

把世界位置转到裁剪空间（渲染目标坐标）。屏幕空间效果、投影计算。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `World Position` | Vector3 | — | `Custom`.In |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `Divide` |

## 4. 内部结构

共 7 个节点：`ComponentMask` ×2、`FunctionOutput` ×1、`WorldPosition` ×1、`FunctionInput` ×1、`Custom` ×1、`Divide` ×1。

全部连线（上游 → 下游.引脚）：

```
`Divide` → 输出 `Result`
`WorldPosition` → 输入 `World Position`.Preview
输入 `World Position` → `Custom`.In
`Custom` → `ComponentMask#2`
`Custom` → `ComponentMask#5`
`ComponentMask#2` → `Divide`.A
`ComponentMask#5` → `Divide`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
