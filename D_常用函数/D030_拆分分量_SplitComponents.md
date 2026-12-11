# D030 · 拆分分量 SplitComponents

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/SplitComponents`
> 目录 `Engine_MaterialFunctions02` · 1 入 4 出 · 8 个内部节点
> 引擎描述：（引擎未填）
> 入选依据：入度 2

---

## 1. 用途

把一个向量拆成四个标量输出。比 `ComponentMask` 少接几次。引擎无描述。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Color` | Vector3 | — | `ComponentMask#64`、`ComponentMask#65`、`ComponentMask#66` 等 4 处 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `RGB` | Vector3 | 输入 `Color` | 直通。 |
| `R` | Float（任意） | `ComponentMask#64` | — |
| `G` | Float（任意） | `ComponentMask#65` | — |
| `B` | Float（任意） | `ComponentMask#66` | — |

## 4. 内部结构

共 8 个节点：`FunctionOutput` ×4、`ComponentMask` ×3、`FunctionInput` ×1。

全部连线（上游 → 下游.引脚）：

```
`ComponentMask#64` → 输出 `R`
`ComponentMask#65` → 输出 `G`
`ComponentMask#66` → 输出 `B`
输入 `Color` → `ComponentMask#64`
输入 `Color` → `ComponentMask#65`
输入 `Color` → `ComponentMask#66`
输入 `Color` → 输出 `RGB`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
