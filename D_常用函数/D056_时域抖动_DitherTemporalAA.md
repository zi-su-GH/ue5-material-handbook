# D056 · 时域抖动 DitherTemporalAA

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/DitherTemporalAA`
> 目录 `Engine_MaterialFunctions02/Utility` · 2 入 1 出 · 16 个内部节点
> 引擎描述：Stipple pattern/Dither  in screen space and time to work well with TemporalAA for things like masked translucency or anisotropic materials
> 入选依据：入度 2

---

## 1. 用途

屏幕空间 + 时间维度的抖动图案，做半透明抖动（TAA 下平滑）代替真透明。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Alpha Threshold` | Scalar | — | `Add#7`.A | — |
| `Random` | Scalar | — | `Multiply#1`.B | 0=no random 1:random(default) |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `Add#6` |

## 4. 内部结构

共 16 个节点：`Add` ×4、`FunctionInput` ×2、`Multiply` ×2、`FunctionOutput` ×1、`Constant2Vector` ×1、`MaterialFunctionCall` ×1、`TextureSample` ×1、`Custom` ×1、`ViewProperty` ×1、`AppendVector` ×1、`ScreenPosition` ×1。

关键参数：`Constant2Vector` = (64.0, 64.0)。

内部调用：`ScreenAlignedPixelToPixelUVs`。

纹理采样节点 1 个。

全部连线（上游 → 下游.引脚）：

```
`Add#6` → 输出 `Result`
`ScreenPosition` → `Add#2`.A
`AppendVector` → `Add#2`.B
常量 (64.0, 64.0) → `MaterialFunctionCall`.TextureResolution
`MaterialFunctionCall` → `TextureSample`.UVs
`Custom` → `Add#3`.A
`Multiply#1` → `Add#3`.B
`Add#2` → `Custom`.p
`Add#7` → `Add#6`.A
输入 `Alpha Threshold` → `Add#7`.A
`Multiply#0` → `Add#7`.B
`TextureSample` → `Multiply#1`.A
输入 `Random` → `Multiply#1`.B
`ViewProperty` → `AppendVector`.A
`ViewProperty` → `AppendVector`.B
`Add#3` → `Multiply#0`.A
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
