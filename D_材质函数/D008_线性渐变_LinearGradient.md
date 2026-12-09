# D008 · 线性渐变 LinearGradient

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/LinearGradient.uasset`
> 目录 `Engine_MaterialFunctions01/Gradient` · 1 入 2 出 · 6 个内部节点
> 一句话：UV0 的 U 或 V 方向上的 0–1 渐变，做遮罩的最简起点。
> 引擎描述：Uses UV Channel 0 to generate a linear gradient along the U or V axis

---

## 1. 用途

输出一个 0 到 1 的线性渐变，方向是 U 或 V。

实现就是一个 `ComponentMask`：取 UV 的 U 分量或 V 分量。6 个节点，纯粹是省事。

做渐变遮罩、边缘淡出、UV 驱动的参数变化时，它比手接 `TextureCoordinate` + `ComponentMask` 少两步。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `UV Channel` | Vector2 | (0, 0, 0) | 采样坐标。不接就用 UV0 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `UGradient` | Scalar | — | 沿 U 轴（横向）的渐变 |
| `VGradient` | Scalar | — | 沿 V 轴（纵向）的渐变 |

## 4. 常用配法

**配法一：垂直淡出。** `VGradient` 接 `Lerp` 的 Alpha，做出「底部实、顶部虚」。

**配法二：横向扫光。** `UGradient` 减去一个随时间移动的偏移，取 `Saturate`，做扫光条。

**配法三：UV 驱动参数。** 渐变乘一个参数，让材质沿某一轴逐渐变化（比如从下到上越来越粗糙）。

**配法四：配合自定义 UV。** `UV Channel` 接 `TextureCoordinate` 的另一套 UV，渐变方向跟着那套 UV 走。

## 5. 坑与自检

### 5.1 坑

**只有 U 和 V，没有斜向。** 要斜向渐变得自己把两个分量加起来再归一化。

**默认接的是 UV0。** 模型换了 UV 布局，渐变方向会跟着变，不是固定的世界方向。要世界方向得接世界坐标。

**渐变是 0–1 线性的。** 想要 S 曲线或指数曲线，输出再接 `SmoothStep` 或 `Power`。

### 5.2 自检 3 问

1. 要的是 U 还是 V？两个输出接反了很常见。
2. 渐变方向该跟 UV 还是跟世界？跟世界就别用这个。
3. 需要曲线吗？线性不够就接 `SmoothStep`。

## 6. 附录 · 元数据

| 项 | 值 |
|---|---|
| 路径 | `/Engine/Functions/Engine_MaterialFunctions01/Gradient/LinearGradient.uasset` |
| 目录 | `Engine_MaterialFunctions01/Gradient` |
| 内部节点数 | 6 |
| 输入 / 输出 | 1 / 2 |
| 可信度 | 引脚、默认值、节点数、引擎描述 = `get_material_info` 实读；配法与坑 = 经验判断 |

---

*D 系列手写 · 数据实读于 UE 5.8.4*
