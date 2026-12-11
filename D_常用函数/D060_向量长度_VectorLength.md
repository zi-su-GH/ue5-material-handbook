# D060 · 向量长度 VectorLength

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/VectorLength`
> 目录 `Engine_MaterialFunctions02/Utility` · 2 入 2 出 · 7 个内部节点
> 引擎描述：返回向量长度。
> 入选依据：入度 14

---

## 1. 用途

输出向量的长度，14 次被其他函数调用。距离计算的基础件。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Vector 3` | Vector3 | — | `Distance#4`.B |
| `Vector 2` | Vector2 | — | `Distance#5`.A |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `V3 Length` | Float（任意） | `Distance#4` |
| `V2 Length` | Float（任意） | `Distance#5` |

## 4. 内部结构

共 7 个节点：`FunctionOutput` ×2、`Distance` ×2、`FunctionInput` ×2、`Constant` ×1。

关键参数：`Constant` = 0。

全部连线（上游 → 下游.引脚）：

```
`Distance#4` → 输出 `V3 Length`
常量 0 → `Distance#4`.A
输入 `Vector 3` → `Distance#4`.B
输入 `Vector 2` → `Distance#5`.A
常量 0 → `Distance#5`.B
`Distance#5` → 输出 `V2 Length`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
