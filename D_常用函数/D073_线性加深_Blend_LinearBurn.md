# D073 · 线性加深 Blend_LinearBurn

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_LinearBurn`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 8 个内部节点
> 引擎描述：Adds the two textures then subtracts one from the result
> 入选依据：目录 Blends 全收

---

## 1. 用途

两值相加后减 1。整体压暗但保留细节。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Base` | Vector3 | — | `Add#1`.A | Base texture input |
| `Blend` | Vector3 | — | `Add#1`.B | Blend texture input |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `Add#2` | Adds the two textures then subtracts one from the result |

## 4. 内部结构

共 8 个节点：`FunctionInput` ×2、`TextureSample` ×2、`Add` ×2、`FunctionOutput` ×1、`Constant` ×1。

关键参数：`Constant` = -1。

纹理采样节点 2 个。

全部连线（上游 → 下游.引脚）：

```
`Add#2` → 输出 `Result`
`TextureSample#15` → 输入 `Base`.Preview
`TextureSample#16` → 输入 `Blend`.Preview
输入 `Base` → `Add#1`.A
输入 `Blend` → `Add#1`.B
`Add#1` → `Add#2`.A
常量 -1 → `Add#2`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
