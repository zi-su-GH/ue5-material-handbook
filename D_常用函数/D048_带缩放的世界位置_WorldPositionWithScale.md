# D048 · 带缩放的世界位置 WorldPositionWithScale

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/WorldPositionWithScale`
> 目录 `Engine_MaterialFunctions02/Texturing` · 1 入 3 出 · 9 个内部节点
> 引擎描述：WorldPosition divided by a number and split into common configurations.
> 入选依据：入度 2

---

## 1. 用途

世界位置除以一个数再拆成多个输出。世界坐标驱动的贴图缩放。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Divisor` | Vector3 | — | `Divide`.B |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `XYZ` | `ComponentMask#13` |
| `XY` | `ComponentMask#14` |
| `Z` | `ComponentMask#17` |

## 4. 内部结构

共 9 个节点：`FunctionOutput` ×3、`ComponentMask` ×3、`WorldPosition` ×1、`Divide` ×1、`FunctionInput` ×1。

全部连线（上游 → 下游.引脚）：

```
`ComponentMask#13` → 输出 `XYZ`
`Divide` → `ComponentMask#13`
`Divide` → `ComponentMask#14`
`Divide` → `ComponentMask#17`
`ComponentMask#14` → 输出 `XY`
`ComponentMask#17` → 输出 `Z`
`WorldPosition` → `Divide`.A
输入 `Divisor` → `Divide`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
