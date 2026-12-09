# D007 · 径向渐变 RadialGradient

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/RadialGradient`
> 目录 `Engine_MaterialFunctions01/Gradient` · 2 入 1 出 · 5 个内部节点
> 引擎描述：Uses UV Channel 0 to create a radial gradient
> 入选依据：目录 Gradient 全收

---

## 1. 用途

UV0 上从中心往外线性衰减的圆形渐变。和指数版相比衰减更平缓。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `CenterPosition` | Vector2 | — | Position in UV space |
| `Radius` | Scalar | — | Radius in fraction of UV Space |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `RadialGradient` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
