# D010 · 廉价对比度 CheapContrast

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/CheapContrast.uasset`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 2 入 1 出 · 10 个内部节点
> 一句话：10 个节点实现的对比度调整，D001/D002 内部都在用它算投影权重。
> 引擎描述：Cheaply adds contrast similar to pulling in edges in Photoshops Levels tool

---

## 1. 用途

把 0–1 的输入往两端推，加大对比度。引擎描述说效果类似 Photoshop 色阶里「拉两边的三角」。

`WorldAlignedTexture` 和 `WorldAlignedNormal` 内部都用它算三个投影面的混合权重——法线的某个分量经过对比度调整后，交界处的过渡就从「糊」变成「干净」。

单独用也顺手：任何需要「让遮罩边缘更硬」但不想用 `Step` 硬切的地方。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `In` | Scalar | 无 | 输入值，通常是 0–1 的遮罩或分量 |
| `Contrast` | Scalar | 0 | 对比度强度。0 = 不变，正数加大对比 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Result` | Scalar | — | 调整后的值 |

## 4. 常用配法

**配法一：让遮罩边缘更硬。** 一张软遮罩接 `In`，`Contrast` 调到 0.5–2，边缘变干净但不至于出现锯齿。

**配法二：理解三平面混合。** 打开 D001 的内部图，能看到它接在法线分量和 `Lerp` 的 Alpha 之间。自己写三平面时照这个接。

**配法三：提亮中间调。** `Contrast` 给负值会把值往中间收，做柔化。

**配法四：配合 `Saturate`。** 输入超范围时先 `Saturate`，否则输出会跑出 0–1。

## 5. 坑与自检

### 5.1 坑

**`Contrast` 默认 0 等于不变。** 接上去没反应是正常的，得给非零值。

**输入超 0–1 时输出也超。** 它不做钳制。上游给了负值或大于 1 的值，结果一样越界。

**它只处理标量。** 三通道颜色要逐通道接，或者用 `CheapContrast_RGB` 那个版本。

**10 个节点，自己接也行。** 公式大致是 `(In - 0.5) * (1 + Contrast) + 0.5`，但引擎版本处理了边界情况，照抄不一定等价。

### 5.2 自检 3 问

1. `Contrast` 给了非零值吗？
2. 输入在 0–1 之间吗？不在就先 `Saturate`。
3. 要处理颜色还是标量？颜色用 `CheapContrast_RGB`。

## 6. 附录 · 元数据

| 项 | 值 |
|---|---|
| 路径 | `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/CheapContrast.uasset` |
| 目录 | `Engine_MaterialFunctions01/ImageAdjustment` |
| 内部节点数 | 10 |
| 输入 / 输出 | 2 / 1 |
| 可信度 | 引脚、默认值、节点数、引擎描述 = `get_material_info` 实读；配法与坑 = 经验判断 |

---

*D 系列手写 · 数据实读于 UE 5.8.4*
