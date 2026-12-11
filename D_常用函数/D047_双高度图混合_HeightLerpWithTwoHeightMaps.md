# D047 · 双高度图混合 HeightLerpWithTwoHeightMaps

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/HeightLerpWithTwoHeightMaps`
> 目录 `Engine_MaterialFunctions02/Texturing` · 6 入 4 出 · 22 个内部节点
> 引擎描述：按两张高度图和过渡值，在两个值或贴图之间插值。
> 入选依据：入度 2

---

## 1. 用途

两张高度图各管一边，按高度差混合。比单高度图版过渡更自然。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Diffuse 1` | Vector3 | — | `LinearInterpolate#18`.B | 输入颜色或贴图，作为底色。 |
| `Diffuse 2` | Vector3 | — | `LinearInterpolate#18`.A | 输入颜色或贴图，随过渡相位增大逐渐显现。 |
| `Transistion Phase` | Scalar | — | `OneMinus`、`Multiply`.B | 输入 0–1 的值。 |
| `Height Texture 1` | Scalar | — | `Add#25`.A、`LinearInterpolate#5`.B | 输入灰度高度图，值在 0–1。 |
| `Height Texture 2` | Scalar | — | `Add#27`.B、`LinearInterpolate#5`.A | 输入灰度高度图，值在 0–1。 |
| `Contrast` | Scalar | — | `MaterialFunctionCall`.Contrast | 内部用廉价对比度函数，多一条指令。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Results` | Float（任意） | `LinearInterpolate#18` | 按高度图和过渡值在 a、b 之间插值的结果。 |
| `Alpha` | Float（任意） | `ComponentMask#16` | 插值系数。取 1 时插到 texture 1。 |
| `Lerp Alpha No Contrast` | Float（任意） | `ComponentMask#3` | 插值系数。取 1 时插到 texture 1。 |
| `Resulting Height Map` | Float（任意） | `LinearInterpolate#5` | 插值系数。 |

## 4. 内部结构

共 22 个节点：`FunctionInput` ×6、`FunctionOutput` ×4、`Add` ×3、`ComponentMask` ×2、`LinearInterpolate` ×2、`OneMinus` ×1、`Multiply` ×1、`Subtract` ×1、`Clamp` ×1、`MaterialFunctionCall` ×1。

内部调用：`CheapContrast`。

全部连线（上游 → 下游.引脚）：

```
`LinearInterpolate#18` → 输出 `Results`
`ComponentMask#16` → 输出 `Alpha`
`Clamp` → `ComponentMask#3`
`ComponentMask#3` → 输出 `Lerp Alpha No Contrast`
输入 `Height Texture 1` → `Add#25`.A
`OneMinus` → `Add#25`.B
`Add#25` → `Add#26`.A
输入 `Transistion Phase` → `OneMinus`
输入 `Diffuse 2` → `LinearInterpolate#18`.A
输入 `Diffuse 1` → `LinearInterpolate#18`.B
`ComponentMask#16` → `LinearInterpolate#18`.Alpha
`Multiply` → `Add#27`.A
输入 `Height Texture 2` → `Add#27`.B
输入 `Transistion Phase` → `Multiply`.B
`Add#26` → `Subtract`.A
`Add#27` → `Subtract`.B
`Subtract` → `Clamp`
`MaterialFunctionCall` → `ComponentMask#16`
`Clamp` → `MaterialFunctionCall`.In
输入 `Contrast` → `MaterialFunctionCall`.Contrast
`LinearInterpolate#5` → 输出 `Resulting Height Map`
输入 `Height Texture 2` → `LinearInterpolate#5`.A
输入 `Height Texture 1` → `LinearInterpolate#5`.B
`ComponentMask#16` → `LinearInterpolate#5`.Alpha
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
