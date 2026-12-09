# A29 · 像素深度 PixelDepth

> 路径 `/Script/Engine.MaterialExpressionPixelDepth` · 分组 场景与深度 · 输出 1 个
> 一句话：当前像素到相机的直线距离，比 SceneDepth 便宜也更好用。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

输出当前像素到相机的距离，单位是厘米，线性。

和 `SceneDepth` 的区别有两层：一是它读的是**当前像素自己**（不是别处），二是它是**线性距离**（SceneDepth 是非线性缓冲值）。做距离衰减、近处淡出，用它更直接。

它比 `SceneDepth` 便宜——不需要读深度纹理，几何阶段就有这个值。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

无。这个节点不接受输入，值只能从面板改。

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

| 引脚 | 说明 |
|---|---|
| `R` | `Float1`，到相机的距离 |

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

无面板可编辑属性。

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：距离淡出。** `PixelDepth` 减一个起始距离，接 `Saturate` 或 `SmoothStep`，再接 Opacity。物体远离相机时淡出。

**配法二：近处淡出。** 反过来用，相机贴近时淡出，避免穿模看到内部。

**配法三：深度分层。** 按距离分几档，每档给不同颜色或粗糙度。做远景简化。

**配法四：配 `SceneDepth` 算厚度。** `SceneDepth − PixelDepth` 是「这个像素背后还有多厚的物体」，水、雾、玻璃的基础。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**单位是厘米。** 想按米算要除 100。

**它不是到相机的「视线距离」而是「深度」。** 屏幕边缘的像素实际距离比输出值大，视角越宽差得越多。要真实距离用 `WorldPosition` 减 `CameraPositionWS` 再 `Length`。

**在半透明材质里它算的是半透明表面自己的距离。** 想读背后不透明物体的距离，用 `SceneDepth`。

**别用它做精确的物理计算。** 深度值在远处精度有限，做精细的雾或水体厚度会有条带。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 要的是当前像素还是背后物体的深度？后者用 `SceneDepth`。
2. 单位是厘米，换算对了吗？
3. 屏幕边缘的偏差在接受范围内吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionPixelDepth` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 场景与深度 |
| 输入引脚 | 无 |
| 输出引脚 | `R` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A28 场景深度 SceneDepth](A28_场景深度_SceneDepth.md)
- [A19 世界位置 WorldPosition](A19_绝对世界位置_WorldPosition.md)

</details>

<!-- footer-index -->

---

> **编号 A29** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A28 SceneDepth](A28_场景深度_SceneDepth.md) ｜ 下一篇 [A30 Noise](A30_噪声_Noise.md)
