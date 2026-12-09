# D009 · 指数径向渐变 RadialGradientExponential

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/RadialGradientExponential.uasset`
> 目录 `Engine_MaterialFunctions01/Gradient` · 5 入 1 出 · 24 个内部节点
> 一句话：从中心往外衰减的圆形渐变，Density 控制衰减曲线；光晕、遮罩、雨滴涟漪都靠它。
> 引擎描述：Creates a radial gradient using the input UV coordinates and applies exponential density with specified density.

---

## 1. 用途

以 `CenterPosition` 为圆心、`Radius` 为半径，生成一圈往外衰减的渐变。

和普通径向渐变的区别在 `Density`：它给衰减曲线加了个指数，能把「慢慢变暗」调成「中心亮、边缘快速消失」。默认值 2.333 是个手调出来的经验值。

做光晕、技能范围指示、雨滴涟漪、暗角（`Invert Density` 打开）、程序化遮罩。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `UVs` | Vector2 | (0.5, 0.5) | 采样位置，默认屏幕中心 |
| `CenterPosition` | Vector2 | (0.5, 0.5) | 圆心在 UV 空间的位置 |
| `Radius` | Scalar | 0.5 | 半径，单位是 UV 空间的比例 |
| `Density` | Scalar | 2.333 | 衰减指数。越大边缘越硬、中心越集中 |
| `Invert Density` | StaticBool | False | 反转衰减方向，变成中心暗边缘亮 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `RadialGradientExponential` | Scalar | — | 0–1 的径向渐变值 |

## 4. 常用配法

**配法一：光晕。** `UVs` 接 UV0，`CenterPosition` 接一个参数，输出乘颜色接 Emissive。参数一动，光晕就在表面跑。

**配法二：技能范围圈。** `Radius` 接参数，`Density` 调大让边缘锐利，输出接 Opacity。做地面指示圈。

**配法三：暗角。** `Invert Density` 打开，中心暗、边缘亮，反相后就是暗角。接后处理材质的 Emissive 做屏幕暗角。

**配法四：涟漪。** 输出接 `Sine` 再 `Saturate`，得到同心圆环。配合 `Time` 让半径动起来。

## 5. 坑与自检

### 5.1 坑

**`Density` 默认 2.333，不是 1。** 这个值让衰减偏硬。想要柔和的渐变（比如光晕）往 1 附近调，想要锐利的圈往 5 以上调。

**`Radius` 是 UV 比例，不是像素。** 填 0.5 表示「半径为 UV 空间的一半」，在非正方形表面上会变成椭圆。

**`UVs` 和 `CenterPosition` 默认都是 (0.5, 0.5)。** 接上去只在中心有一个点，看起来像没生效。要渐变覆盖全表面，`Radius` 得调到 1 以上。

**在非正方形表面上是椭圆。** UV 的 U 和 V 比例不同，圆会变椭圆。要正圆得按宽高比修正 UV。

### 5.2 自检 3 问

1. `Radius` 够大吗？太小只有一个点。
2. `Density` 是想要的软硬吗？默认 2.333 偏硬。
3. 表面是正方形吗？不是的话圆会变椭圆。

## 6. 附录 · 元数据

| 项 | 值 |
|---|---|
| 路径 | `/Engine/Functions/Engine_MaterialFunctions01/Gradient/RadialGradientExponential.uasset` |
| 目录 | `Engine_MaterialFunctions01/Gradient` |
| 内部节点数 | 24 |
| 输入 / 输出 | 5 / 1 |
| 可信度 | 引脚、默认值、节点数、引擎描述 = `get_material_info` 实读；配法与坑 = 经验判断 |

---

*D 系列手写 · 数据实读于 UE 5.8.4*
