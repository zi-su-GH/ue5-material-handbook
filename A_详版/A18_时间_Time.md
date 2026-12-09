# A18 · 时间 Time

> 路径 `/Script/Engine.MaterialExpressionTime` · 分组 算术与数学 · 输出 1 个
> 一句话：引擎从启动到现在的秒数，做所有周期性动画的源头。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

输出引擎运行时间，单位秒。

所有「动起来」的效果最终都从它来：流动、闪烁、旋转、脉冲。接 `Sine` 做周期振荡，接 `Panner` 做流动，乘系数接 UV 做滚动。

它本身是个不断增大的数，不接任何东西。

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
| `（无名）` | `Float1`，秒 |

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `Period` | Float | `0.0` | 回绕周期。0 = 一直累加不回绕 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：周期脉冲。** `Time` × 速度 → `Sine` → `Saturate`，得到 0–1 的呼吸曲线。做发光脉冲、心跳。

**配法二：连续滚动。** `Time` 乘一个系数接 UV 的偏移，做无限滚动。注意值一直增大，长期运行会精度下降。

**配法三：接 `Period` 回绕。** `Period` 填 1000，时间到 1000 秒回到 0。长时间运行的展示项目必须设，否则浮点精度掉得厉害。

**配法四：做「一次性」动画。** `Time` 减去材质开始显示的时间，配合 `Saturate` 做开场动画。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**`Period` 默认 0，永远不回绕。** 实读 `Period = 0.0`。跑几小时后数值很大，浮点精度下降，高频动画会抖。展示类项目设个周期。

**它不受游戏暂停影响。** 材质里的 `Time` 是引擎真实时间，暂停时还在走。过场动画里想让效果停住，得用自定义时间参数代替。

**它没有「开始」概念。** 材质加载时 `Time` 已经是当前引擎时间，不是从 0 开始。做一次性动画要自己记起点。

**它不提供「从材质开始显示起算」的时间。** 要有相对起点的动画，得自己在蓝图侧把开始时间传进来做减法，节点本身做不到。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 长时间运行会精度下降吗？需要的话设 `Period`。
2. 暂停时该停吗？该停就换成参数驱动。
3. 要「从 0 开始」的动画吗？`Time` 做不到。

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionTime` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 算术与数学 |
| 输入引脚 | 无 |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A09 平移UV Panner](A09_平移UV_Panner.md)
- [A08 纹理坐标 TextureCoordinate](A08_纹理坐标_TexCoord_TextureCoordinate.md)

</details>

<!-- footer-index -->

---

> **编号 A18** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A17 Desaturation](A17_去饱和_Desaturation.md) ｜ 下一篇 [A19 WorldPosition](A19_绝对世界位置_WorldPosition.md)
