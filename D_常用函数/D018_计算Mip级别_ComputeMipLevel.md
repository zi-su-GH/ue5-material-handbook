# D018 · 计算Mip级别 ComputeMipLevel

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ComputeMipLevel`
> 目录 `Engine_MaterialFunctions01/Texturing` · 2 入 1 出 · 15 个内部节点
> 引擎描述：（引擎未填）
> 入选依据：入度 3

---

## 1. 用途

按 UV 的屏幕导数算当前像素的 mip 级别，输出标量。手动控制采样精度时用。引擎这条没有描述。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Texture Size` | Vector2 | — | `ComponentMask` | Custom Mip math needs to know the size of your texture in Pixels |
| `UVs` | Vector2 | — | `DDX`.Value、`DDY`.Value | UVs to compute Mips from |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `MipLevel` | `Custom` |

## 4. 内部结构

共 15 个节点：`DotProduct` ×2、`FunctionInput` ×2、`Multiply` ×2、`FunctionOutput` ×1、`DDX` ×1、`If` ×1、`SquareRoot` ×1、`DDY` ×1、`TextureCoordinate` ×1、`Constant` ×1、`Custom` ×1、`ComponentMask` ×1。

关键参数：`Constant` = 2048。

全部连线（上游 → 下游.引脚）：

```
`Custom` → 输出 `MipLevel`
`Multiply#58` → `DotProduct#22`.A
`Multiply#58` → `DotProduct#22`.B
输入 `UVs` → `DDX`.Value
`DotProduct#22` → `If`.A
`DotProduct#23` → `If`.B
`DotProduct#22` → `If`.A > B
`DotProduct#23` → `If`.A < B
`If` → `SquareRoot`
`Multiply#59` → `DotProduct#23`.A
`Multiply#59` → `DotProduct#23`.B
输入 `UVs` → `DDY`.Value
常量 2048 → 输入 `Texture Size`.Preview
`TextureCoordinate` → 输入 `UVs`.Preview
`SquareRoot` → `Custom`.X
`DDX` → `Multiply#58`.A
`ComponentMask` → `Multiply#58`.B
`DDY` → `Multiply#59`.A
`ComponentMask` → `Multiply#59`.B
输入 `Texture Size` → `ComponentMask`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
