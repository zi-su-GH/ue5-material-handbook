# A15 · 通道掩码 Mask_ComponentMask

> 路径 `/Script/Engine.MaterialExpressionComponentMask` · 分组 向量与通道 · 输出 1 个
> 一句话：按勾选挑出通道，输出类型随勾选数量变化。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

从多通道值里挑出需要的通道。

两种场景：把采样节点的一个通道拆出来当遮罩（`R` 通道接粗糙度），或者把 RGB 转成单通道做灰度比较。

它最实用的地方是输出类型随勾选变——勾 1 个出标量，下游接 `Float1` 输入不会报错也不会补通道。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `None` | 待拆的值，通常是采样节点的 `RGBA` 或 `RGB` |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型随勾选数量变：勾 1 个是 `Float1`，勾 2 个是 `Float2`，勾 3 个是 `Float3`，勾 4 个是 `Float4`。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `R` | Bool | `False` | 是否取 R 通道 |
| `G` | Bool | `False` | 是否取 G 通道 |
| `B` | Bool | `False` | 是否取 B 通道 |
| `A` | Bool | `False` | 是否取 A 通道 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：拆通道。** 采样节点 `RGBA` → `ComponentMask`（只勾 R）→ 接粗糙度。通道打包材质的标准动作。

**配法二：取灰度。** 勾 R、G、B 三个，输出三通道但值相同，做「把彩色转灰度」的近似（不如 `Desaturation` 准）。

**配法三：去 Alpha。** 输入是 `RGBA`，只勾 RGB，输出 `Float3`，接不接受 Alpha 的输入。

**配法四：配合 Append 重组。** 拆两个通道出来换位置再 `AppendVector`，做通道顺序调整。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**默认一个都不勾。** 实读 CDO 四个全 `False`。新建后不勾，输出是空的（按下游需要的通道数补 0）。编辑器新建时默认勾选状态以面板为准，但**用之前一定看一眼**。

**勾选顺序决定通道顺序，不是原始顺序。** 勾 B 再勾 R，输出是 (B, R)，不是 (R, B)。这个顺序在接 `AppendVector` 或比较时很重要。

**它不改变数值，只改变通道数。** 勾 R 得到的是 R 的原值，不是「R 归一化」或「R 加权」。

**能直接用采样节点的单通道引脚就别用它。** `TextureSample` 自带 `R`/`G`/`B`/`A` 输出，直接连省一个节点。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 勾了通道吗？默认全不勾。
2. 输出通道数对得上下游输入吗？
3. 采样节点自己有单通道输出，这里是不是多此一举？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionComponentMask` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 向量与通道 |
| 输入引脚 | `None` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A02 纹理采样 TextureSample](A02_纹理采样_TextureSample.md)
- [A16 拼接向量 AppendVector](A16_拼接向量_AppendVector.md)
- [A17 去饱和 Desaturation](A17_去饱和_Desaturation.md)

</details>

<!-- footer-index -->

---

> **编号 A15** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A14 OneMinus](A14_一减_OneMinus.md) ｜ 下一篇 [A16 AppendVector](A16_拼接向量_AppendVector.md)
