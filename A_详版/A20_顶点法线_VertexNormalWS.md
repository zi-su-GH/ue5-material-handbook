# A20 · 顶点法线 VertexNormalWS

> 路径 `/Script/Engine/MaterialExpressionVertexNormalWS` · 分组 坐标与空间 · 输出 1 个
> 一句话：顶点法线，世界空间；不是像素法线，两者在法线贴图下差别巨大。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

输出网格顶点法线的世界空间方向，范围 −1 到 1。

典型用途是坡度判断：`Z` 分量接近 1 是平面，接近 0 是竖直面。做「朝上的面长草、朝下的面长苔藓」这类规则。

它取的是**几何法线**，不含法线贴图的扰动，也不含顶点法线的插值平滑（这点与 `PixelNormalWS` 不同）。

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
| `（无名）` | `Float3`，归一化的世界空间法线 |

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

**配法一：坡度混合。** `VertexNormalWS` 的 `Z` → `SmoothStep` → 混合权重。朝上的面铺草，侧面铺石头。

**配法二：世界空间法线输出。** 直接接 Normal 引脚，等于关掉法线贴图，用几何法线着色。某些风格化材质需要。

**配法三：做三平面映射的权重。** XYZ 分别取绝对值归一化，作为三个投影方向的混合权重。

**配法四：判断朝向。** `DotProduct(VertexNormalWS, 一个方向)`，得到「朝那个方向的程度」，做定向积雪、定向受光。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**它不含法线贴图。** 接了法线贴图的材质，`VertexNormalWS` 仍是几何法线。要含扰动的用法线用 `PixelNormalWS`。

**它不随法线贴图或顶点动画变化。** 顶点位移（WPO）改了几何形状，`VertexNormalWS` 在部分情况下不重新计算，导致光照错误（具体行为依管线而定，遇到再查）。

**范围是 −1 到 1，不是 0 到 1。** 直接拿去做颜色会看到一大片黑（负值被截断）。要做颜色先乘 0.5 加 0.5。

**坡度判断用 `Z`，别用长度。** 法线是归一化的，长度永远是 1。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 要几何法线还是含法线贴图的法线？后者用 `PixelNormalWS`。
2. 用之前归一化了吗？不需要，它已经是归一化的。
3. 拿去做颜色前做过重映射吗？−1 到 1 要转成 0–1。

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine/MaterialExpressionVertexNormalWS` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 坐标与空间 |
| 输入引脚 | 无 |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A19 世界位置 WorldPosition](A19_绝对世界位置_WorldPosition.md)
- [A04 菲涅尔 Fresnel](A04_菲涅尔_Fresnel.md)
- [A21 点积 DotProduct](A21_点积_DotProduct.md)

</details>

<!-- footer-index -->

---

> **编号 A20** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A19 WorldPosition](A19_绝对世界位置_WorldPosition.md) ｜ 下一篇 [A21 DotProduct](A21_点积_DotProduct.md)
