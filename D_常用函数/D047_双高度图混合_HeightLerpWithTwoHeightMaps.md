# D047 · 双高度图混合 HeightLerpWithTwoHeightMaps

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/HeightLerpWithTwoHeightMaps`
> 目录 `Engine_MaterialFunctions02/Texturing` · 6 入 4 出 · 22 个内部节点
> 引擎描述：Lerp between two values or textures based off of two height map and a transition value.
> 入选依据：入度 2

---

## 1. 用途

两张高度图各管一边，按高度差混合。比单高度图版过渡更自然。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Diffuse 1` | Vector3 | — | `LinearInterpolate#18`.B | Enter a color or texture. This texture Acts as the base. |
| `Diffuse 2` | Vector3 | — | `LinearInterpolate#18`.A | Enter a color or texture. This texture is exposed as the Transistion Phase increases. |
| `Transistion Phase` | Scalar | — | `OneMinus`、`Multiply`.B | Enter a value between 0-1. |
| `Height Texture 1` | Scalar | — | `Add#25`.A、`LinearInterpolate#5`.B | Enter a grayscale heightmap with values between 0-1. |
| `Height Texture 2` | Scalar | — | `Add#27`.B、`LinearInterpolate#5`.A | Enter a grayscale heightmap with values between 0-1. |
| `Contrast` | Scalar | — | `MaterialFunctionCall`.Contrast | Uses cheap contrast function and adds one instruction. |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Results` | `LinearInterpolate#18` | Lerped result of value a and b based off of the input heightmap and transition value. |
| `Alpha` | `ComponentMask#16` | Value used in lerp function. Positive 1 lerps to texture 1 |
| `Lerp Alpha No Contrast` | `ComponentMask#3` | Value used in lerp function. Positive 1 lerps to texture 1. |
| `Resulting Height Map` | `LinearInterpolate#5` | Value used in lerp function. |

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
