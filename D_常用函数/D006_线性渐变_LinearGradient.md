# D006 · 线性渐变 LinearGradient

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/LinearGradient`
> 目录 `Engine_MaterialFunctions01/Gradient` · 1 入 2 出 · 6 个内部节点
> 引擎描述：用 UV0 沿 U 或 V 轴生成线性渐变。
> 入选依据：入度 8

---

## 1. 用途

UV0 上沿 U 或 V 的 0–1 线性渐变。两者都是 `ComponentMask` 的封装，做遮罩最省事的起点。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `UV Channel` | Vector2 | — | `ComponentMask#8`、`ComponentMask#4` |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `UGradient` | Float（任意） | `ComponentMask#4` | 沿 UV0 的 U 轴渐变。 |
| `VGradient` | Float（任意） | `ComponentMask#8` | 沿 UV0 的 V 轴渐变。 |

## 4. 内部结构

共 6 个节点：`FunctionOutput` ×2、`ComponentMask` ×2、`TextureCoordinate` ×1、`FunctionInput` ×1。

全部连线（上游 → 下游.引脚）：

```
`ComponentMask#8` → 输出 `VGradient`
输入 `UV Channel` → `ComponentMask#8`
`ComponentMask#4` → 输出 `UGradient`
输入 `UV Channel` → `ComponentMask#4`
`TextureCoordinate` → 输入 `UV Channel`.Preview
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
