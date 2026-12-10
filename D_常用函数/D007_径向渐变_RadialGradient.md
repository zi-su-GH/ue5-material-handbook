# D007 · 径向渐变 RadialGradient

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/RadialGradient`
> 目录 `Engine_MaterialFunctions01/Gradient` · 2 入 1 出 · 5 个内部节点
> 引擎描述：Uses UV Channel 0 to create a radial gradient
> 入选依据：目录 Gradient 全收

---

## 1. 用途

UV0 上从中心往外线性衰减的圆形渐变。和指数版相比衰减更平缓。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `CenterPosition` | Vector2 | — | `SphereMask`.B | Position in UV space |
| `Radius` | Scalar | — | `SphereMask`.Radius | Radius in fraction of UV Space |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `RadialGradient` | `SphereMask` |

## 4. 内部结构

共 5 个节点：`FunctionInput` ×2、`FunctionOutput` ×1、`TextureCoordinate` ×1、`SphereMask` ×1。

全部连线（上游 → 下游.引脚）：

```
`SphereMask` → 输出 `RadialGradient`
`TextureCoordinate` → `SphereMask`.A
输入 `CenterPosition` → `SphereMask`.B
输入 `Radius` → `SphereMask`.Radius
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
