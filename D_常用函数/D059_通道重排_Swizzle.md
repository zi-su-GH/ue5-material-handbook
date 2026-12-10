# D059 · 通道重排 Swizzle

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/Swizzle`
> 目录 `Engine_MaterialFunctions02/Utility` · 2 入 2 出 · 14 个内部节点
> 引擎描述：（引擎未填）
> 入选依据：入度 7

---

## 1. 用途

按参数任意重排通道顺序。比 `ComponentMask` 灵活。引擎无描述。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `XY` | Vector2 | — | `ComponentMask#0`、`ComponentMask#2` | Input the Vector2 you want swizzled |
| `XYZ` | Vector3 | — | `ComponentMask#4`、`ComponentMask#5`、`ComponentMask#7` | Input Vector3 you want Swizzled |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `YX` | `AppendVector#0` |
| `YXZ` | `AppendVector#4` |

## 4. 内部结构

共 14 个节点：`ComponentMask` ×5、`AppendVector` ×3、`FunctionOutput` ×2、`FunctionInput` ×2、`TextureCoordinate` ×1、`Constant3Vector` ×1。

关键参数：`Constant3Vector` = (0, 0, 0)。

全部连线（上游 → 下游.引脚）：

```
`AppendVector#0` → 输出 `YX`
`TextureCoordinate` → 输入 `XY`.Preview
输入 `XY` → `ComponentMask#0`
输入 `XY` → `ComponentMask#2`
`ComponentMask#2` → `AppendVector#0`.A
`ComponentMask#0` → `AppendVector#0`.B
常量 (0, 0, 0) → 输入 `XYZ`.Preview
`AppendVector#4` → 输出 `YXZ`
输入 `XYZ` → `ComponentMask#4`
`ComponentMask#5` → `AppendVector#2`.A
`ComponentMask#4` → `AppendVector#2`.B
输入 `XYZ` → `ComponentMask#5`
输入 `XYZ` → `ComponentMask#7`
`AppendVector#2` → `AppendVector#4`.A
`ComponentMask#7` → `AppendVector#4`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
