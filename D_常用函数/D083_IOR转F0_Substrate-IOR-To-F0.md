# D083 · IOR转F0 Substrate-IOR-To-F0

> 路径 `/Engine/Functions/Substrate/Substrate-IOR-To-F0`
> 目录 `Substrate` · 1 入 1 出 · 3 个内部节点
> 引擎描述：Convert a dieletric IOR into a F0 value.
> 入选依据：入度 6

---

## 1. 用途

把电介质的折射率换算成 F0 反射率。Substrate 里配 BSDF 用。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `IOR` | Scalar | — | `Custom`.IOR |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `F0` | `Custom` | F0 value based on input IOR |

## 4. 内部结构

共 3 个节点：`FunctionOutput` ×1、`FunctionInput` ×1、`Custom` ×1。

全部连线（上游 → 下游.引脚）：

```
`Custom` → 输出 `F0`
输入 `IOR` → `Custom`.IOR
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
