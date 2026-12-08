# A16 · 拼接向量 AppendVector

> 路径 `/Script/Engine.MaterialExpressionAppendVector` · 分组 向量与通道 · 输出 1 个
> 一句话：把两路接起来变成一个更高维的向量，是拼接不是相加。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

把两路值首尾相接成一个更宽的向量。

最常见的场景是手工构造 UV 或坐标：一个标量当 U，另一个标量当 V，拼成 `Float2` 接采样节点。

它是「拼接」不是「相加」：0.5 和 0.7 拼起来是 (0.5, 0.7)，不是 1.2。这一点在名字上叫 Append（追加）而不是 Add，但中文里「拼接」两个字仍然容易和「相加」混。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `A` | 前半段。标量或低维向量 |
| `B` | 后半段。接在 A 后面 |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，通道数等于两输入通道数之和。两个标量拼成 `Float2`，一个 `Float2` 加一个标量拼成 `Float3`。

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

**配法一：手工造 UV。** 两个 `ScalarParameter` → `AppendVector` → 采样节点的 UV。做独立的 U/V 平铺控制。

**配法二：拼三通道。** `Float2` + 一个标量 = `Float3`。从两个来源拼出一个坐标或颜色。

**配法三：拼四通道。** `Float3` + 标量 = `Float4`，做带 Alpha 的颜色。

**配法四：通道重排。** 拆出两个通道交换位置再拼，做通道顺序修正。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**它是拼接，不是相加。** 两个 0.5 拼起来是 (0.5, 0.5) 不是 1.0。用错会得到完全不同的结果且不报错。

**总通道数超过 4 会怎样。** 两个 `Float3` 拼起来是 6 通道，材质引脚最多 4 通道，引擎会报编译错误或截断（未逐项验证，遇到时看编译输出）。

**拼出来的顺序是 A 在前 B 在后。** 做 UV 时别把 U/V 拼反了，反了贴图会转 90 度。

**已经有 `Append3Vector` / `Append4Vector`。** 这两个是显式指定输出维度，语义更清楚，用在需要固定 3 或 4 通道的场合。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 是要拼接还是相加？相加用 `Add`。
2. 顺序对吗？A 在前 B 在后。
3. 总通道数超过 4 了吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionAppendVector` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 向量与通道 |
| 输入引脚 | `A`、`B` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A15 通道掩码 ComponentMask](A15_通道掩码_Mask_ComponentMask.md)
- [A08 纹理坐标 TextureCoordinate](A08_纹理坐标_TexCoord_TextureCoordinate.md)

</details>

<!-- footer-index -->

---

> **编号 A16** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A15 ComponentMask](A15_通道掩码_Mask_ComponentMask.md) ｜ 下一篇 [A17 Desaturation](A17_去饱和_Desaturation.md)
