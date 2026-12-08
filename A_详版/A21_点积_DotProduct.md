# A21 · 点积 DotProduct

> 路径 `/Script/Engine.MaterialExpressionDotProduct` · 分组 算术与数学 · 输出 1 个
> 一句话：两个方向有多接近，一个数就够；做定向遮罩、坡度、边缘光的核心运算。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

点积：`|A||B|cosθ`。两路都是单位向量时，输出就是夹角的余弦，1 表示同向、0 表示垂直、−1 表示反向。

材质里它主要用来做「朝向判断」：这个面朝不朝上、朝不朝光、朝不朝相机。比拆法线的 XYZ 分量更通用，因为可以跟任意方向比。

坡度混合、定向积雪、方向性受光、边缘光的另一种算法，都是它。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `A` | 第一路向量 |
| `B` | 第二路向量 |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，`Float1`，范围 −1 到 1（两路都归一化时）。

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

**配法一：坡度。** `DotProduct(VertexNormalWS, (0,0,1))`，输出接 `SmoothStep`，得到「朝上程度」。朝上的面长草。

**配法二：定向受光。** `DotProduct(VertexNormalWS, 太阳方向)`，做「哪一面被太阳晒到」，做定向的干湿、积雪、风化。

**配法三：视线夹角。** `DotProduct(VertexNormalWS, CameraVectorWS)`，得到菲涅尔的等价物。比 `Fresnel` 节点可控，但没内置 F0。

**配法四：UV 对齐判断。** 两路 UV 方向的点积，判断两个方向是否一致。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**输入没归一化时结果不是余弦。** 两个长度为 2 的向量点积是 4 倍余弦，会超出 −1 到 1。前面接 `Normalize`。

**−1 到 1 的范围直接当遮罩会出负值。** 一半的输出是负数，接进颜色被截成黑。用 `Saturate` 或先乘 0.5 加 0.5。

**它跟 `CrossProduct` 别混。** 点积出标量（有多接近），叉积出向量（垂直方向）。

**常量向量用 `Constant3Vector` 填。** 比如 (0,0,1) 表示世界上方，别用 `WorldPosition` 之类会变的东西。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 两路都归一化了吗？
2. 输出有负值吗？做遮罩前要处理。
3. 要的是接近程度（点积）还是垂直方向（叉积）？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionDotProduct` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 算术与数学 |
| 输入引脚 | `A`、`B` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A20 顶点法线 VertexNormalWS](A20_顶点法线_VertexNormalWS.md)
- [A04 菲涅尔 Fresnel](A04_菲涅尔_Fresnel.md)

</details>

<!-- footer-index -->

---

> **编号 A21** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A20 VertexNormalWS](A20_顶点法线_VertexNormalWS.md) ｜ 下一篇 [A22 If](A22_条件_If.md)
