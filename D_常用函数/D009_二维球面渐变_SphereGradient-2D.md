# D009 · 二维球面渐变 SphereGradient-2D

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/SphereGradient-2D`
> 目录 `Engine_MaterialFunctions01/Gradient` · 3 入 3 出 · 21 个内部节点
> 引擎描述：生成一个渐变，表示以指定点为中心的球体深度。
> 入选依据：目录 Gradient 全收

---

## 1. 用途

UV 空间里模拟球面深度：中心最亮、边缘按球面法线衰减。做圆形物体的假体积感，三个输出是不同通道组合。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `UVs` | Vector2 | — | `Distance`.A | UV 空间里的位置。 |
| `CenterPosition` | Vector2 | — | `Distance`.B | UV 空间里的位置。 |
| `Radius` | Scalar | — | `Multiply#32`.A、`Multiply#32`.B、`Clamp#11`.Max 等 7 处 | 半径，按 UV 空间的比例。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `Result 0-1` | Float（任意） | `Clamp#12` |
| `Result Diameter` | Float（任意） | `Multiply#1` |
| `Result Radius` | Float（任意） | `Multiply#74` |

## 4. 内部结构

共 21 个节点：`Multiply` ×7、`FunctionOutput` ×3、`FunctionInput` ×3、`Clamp` ×2、`TextureCoordinate` ×1、`Distance` ×1、`Subtract` ×1、`SquareRoot` ×1、`Divide` ×1、`Max` ×1。

全部连线（上游 → 下游.引脚）：

```
`Clamp#12` → 输出 `Result 0-1`
`TextureCoordinate` → 输入 `UVs`.Preview
输入 `UVs` → `Distance`.A
输入 `CenterPosition` → `Distance`.B
`Distance` → `Multiply#31`.A
输入 `Radius` → `Multiply#32`.A
输入 `Radius` → `Multiply#32`.B
`Clamp#11` → `Multiply#33`.A
`Clamp#11` → `Multiply#33`.B
`Multiply#32` → `Subtract`.A
`Multiply#33` → `Subtract`.B
`Max` → `SquareRoot`
`Multiply#31` → `Clamp#11`
输入 `Radius` → `Clamp#11`.Max
`Multiply#1` → 输出 `Result Diameter`
`SquareRoot` → `Multiply#1`.A
输入 `Radius` → `Multiply#2`.A
`Multiply#74` → 输出 `Result Radius`
`SquareRoot` → `Multiply#23`.A
输入 `Radius` → `Multiply#23`.B
`SquareRoot` → `Divide`.A
输入 `Radius` → `Divide`.B
`Divide` → `Clamp#12`
`Clamp#12` → `Multiply#74`.A
输入 `Radius` → `Multiply#74`.B
`Subtract` → `Max`.A
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
