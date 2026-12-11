# D022 · 按中心缩放UV ScaleUVsByCenter

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ScaleUVsByCenter`
> 目录 `Engine_MaterialFunctions01/Texturing` · 2 入 2 出 · 16 个内部节点
> 引擎描述：（引擎未填）
> 入选依据：入度 4

---

## 1. 用途

以 UV 中心为锚点缩放，不影响其他区域的采样。做局部放大、径向缩放动画。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Texture Scale` | Vector2 | — | `Divide#4`.B、`Divide#5`.B | Scale factor. Default = 1 |
| `UVs` | Vector2 | — | `Divide#4`.A | UVs. Only need to plug in if you want a different UV channel. |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `UVs` | `Subtract` |
| `0-1 mask` | `Multiply` |

## 4. 内部结构

共 16 个节点：`Constant` ×3、`FunctionOutput` ×2、`FunctionInput` ×2、`Divide` ×2、`SphereMask` ×2、`Add` ×1、`TextureCoordinate` ×1、`Subtract` ×1、`MaterialFunctionCall` ×1、`Multiply` ×1。

关键参数：`Constant` = 1；`Constant` = 0.5 ×2。

内部调用：`BreakOutFloat2Components`。

全部连线（上游 → 下游.引脚）：

```
`Subtract` → 输出 `UVs`
`Divide#4` → `Add`.A
常量 0.5 → `Add`.B
常量 1 → 输入 `Texture Scale`.Preview
`Add` → `Subtract`.A
`Divide#5` → `Subtract`.B
输入 `UVs` → `Divide#4`.A
输入 `Texture Scale` → `Divide#4`.B
常量 0.5 → `Divide#5`.A
输入 `Texture Scale` → `Divide#5`.B
`TextureCoordinate` → 输入 `UVs`.Preview
`Subtract` → `MaterialFunctionCall`.Float2
`MaterialFunctionCall` → `SphereMask#29`.A
常量 0.5 → `SphereMask#29`.B
常量 0.5 → `SphereMask#30`.A
`MaterialFunctionCall` → `SphereMask#30`.B
`SphereMask#30` → `Multiply`.A
`SphereMask#29` → `Multiply`.B
`Multiply` → 输出 `0-1 mask`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
