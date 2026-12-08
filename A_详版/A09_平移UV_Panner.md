# A09 · 平移UV Panner

> 路径 `/Script/Engine.MaterialExpressionPanner` · 分组 纹理与采样 · 输出 1 个
> 一句话：按时间给 UV 加一个速度，让贴图自己流动起来。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

把 UV 随时间平移，做出流动效果。

本质是 `UV + Time × Speed`，但它把这个运算封成了节点，还留了 `Time` 和 `Speed` 两个引脚，方便接自定义时间和动态速度。

流水、熔岩、传送带、能量护盾、滚动字幕背景，都是它。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `Coordinate` | 原始 UV。不接就用 `ConstCoordinate` 指的通道 |
| `Time` | 时间输入。不接用引擎的 `Time`，接了可以用自定义时间（受暂停影响） |
| `Speed` | 速度向量。不接用面板上的 `SpeedX` / `SpeedY` |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

| 引脚 | 说明 |
|---|---|
| `（无名）` | `Float2`，平移后的 UV |

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `SpeedX` | Float | `0.0` | U 方向速度，单位是「UV/秒」 |
| `SpeedY` | Float | `0.0` | V 方向速度 |
| `ConstCoordinate` | Byte | `0` | `Coordinate` 未接时用哪套 UV |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：流水。** `TextureCoordinate` → `Panner`（SpeedY 填 0.1）→ 采样节点。0.1 表示每秒流 0.1 个 UV 周期，慢速流动。

**配法二：斜向流动。** SpeedX 和 SpeedY 都给非零值，流动方向是斜的。相等时正好 45 度。

**配法三：双层反向。** 两份同样的贴图，一个 SpeedY 正、一个负，用 `LinearInterpolate` 混。做水波、烟雾的层次感。

**配法四：接自定义时间。** `Time` 引脚接一个乘过系数的 `Time`，可以整体加速或减速，也能在暂停时冻结流动（引擎的默认时间不受暂停影响，这点容易踩坑）。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**速度默认全 0，接上去毫无变化。** 实读 `SpeedX = SpeedY = 0.0`。新建的 Panner 什么都不做，很容易以为节点坏了。

**速度单位是「UV/秒」，不是像素。** 填 1 表示每秒走完一整个 UV 周期。想「3 秒走完一遍」就填 1/3。

**远距离会拉伸。** 流动速度在屏幕空间不均匀，掠射角看水面时贴图会被拉长。这是 UV 投影方式的问题，不是 Panner 的问题。

**不接 Time 时用的是引擎全局时间。** 游戏暂停时它还在走（除非改时间膨胀）。过场动画里想让流动停住，必须显式接一个受控的 Time。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. SpeedX / SpeedY 填了吗？默认是 0。
2. 速度是按「UV/秒」估的吗？不是像素。
3. 需要暂停时停住吗？需要就接自定义 `Time`。

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionPanner` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 纹理与采样 |
| 输入引脚 | `Coordinate`、`Time`、`Speed` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A08 纹理坐标 TextureCoordinate](A08_纹理坐标_TexCoord_TextureCoordinate.md)
- [A18 时间 Time](A18_时间_Time.md)
- [A02 纹理采样 TextureSample](A02_纹理采样_TextureSample.md)

</details>

<!-- footer-index -->

---

> **编号 A09** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A08 TextureCoordinate](A08_纹理坐标_TexCoord_TextureCoordinate.md) ｜ 下一篇 [A10 Multiply](A10_乘法_Multiply.md)
