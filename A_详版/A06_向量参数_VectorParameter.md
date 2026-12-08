# A06 · 向量参数 VectorParameter

> 路径 `/Script/Engine.MaterialExpressionVectorParameter` · 分组 参数 · 输出 6 个引脚（RGB / R / G / B / A / RGBA）
> 一句话：能在实例里改的四通道值，九成当颜色用，剩下一成当方向或偏移。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

在材质图上出一个四通道值，能在实例里改。

和 `Constant3Vector` 的区别在「能不能在实例里改」和「有没有 Alpha」。做调色、色偏、自发光颜色这类需要按变体换的颜色，用它而不是常量。

六个输出引脚是它的实用之处：要整色接 `RGB`，要单通道接 `R`/`G`/`B`，要带透明接 `RGBA`。比接 `RGB` 再用 `ComponentMask` 省一个节点。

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
| `RGB` | 3 通道 |
| `R` | 1 通道 |
| `G` | 1 通道 |
| `B` | 1 通道 |
| `A` | 1 通道 |
| `RGBA` | 4 通道 |

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `ParameterName` | String | `Param` | 参数名，重名会合并 |
| `DefaultValue` | LinearColor | `(0,0,0,0)` | 父材质默认颜色，实例未覆盖时用它 |
| `Group` | Name | `None` | 实例面板分组 |
| `SortPriority` | Int | `32` | 组内排序 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：当基础色。** `RGB` 接 Base Color。做同一套材质的多配色变体时，这是标准做法——复制实例，改颜色，不用复制材质。

**配法二：当自发光色。** `RGB` 乘一个 `ScalarParameter`（强度）接 Emissive。颜色和亮度分开控，美术调起来顺手。

**配法三：用 Alpha 当开关量。** `A` 接某处的 Alpha 或当遮罩。注意 `DefaultValue` 的 Alpha 默认是 0，不填就是全透明。

**配法四：当偏移向量。** `RGB` 接 World Position Offset，做顶点偏移。这时 `DefaultValue` 的数值就是偏移量，单位是厘米。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**默认值全 0 就是全黑。** 实读默认 `(0,0,0,0)`，新建后不填颜色，接 Base Color 出来是黑物体。

**Alpha 默认 0，不是 1。** 用 `RGBA` 接需要不透明的地方，结果是全透明。这一点与采样节点的「无 Alpha 补 1」相反，容易记混。

**四个通道的价值不在颜色。** 想做「一个参数控四个遮罩」，用 `R`/`G`/`B`/`A` 分别接不同分支，比开四个标量参数省参数条目。

**它不能替代 `Constant3Vector` 的位置。** 常量参与常量折叠，某些编译器优化只对常量生效。定死不动的值还是用常量，性能上更干净（经验判断，未实测差异）。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 用 `RGBA` 输出的地方，Alpha 填了吗？默认是 0。
2. 这个颜色需要做变体吗？不需要就用 `Constant3Vector`。
3. 参数名和别的向量参数重名了吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionVectorParameter` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 参数 |
| 输入引脚 | 无 |
| 输出引脚 | `RGB`、`R`、`G`、`B`、`A`、`RGBA` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A01 常量三通道 Constant3Vector](A01_常量三通道_Constant3Vector.md)
- [A05 标量参数 ScalarParameter](A05_标量参数_ScalarParameter.md)
- [A10 乘法 Multiply](A10_乘法_Multiply.md)

</details>

<!-- footer-index -->

---

> **编号 A06** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A05 ScalarParameter](A05_标量参数_ScalarParameter.md) ｜ 下一篇 [A07 TextureSampleParameter2D](A07_纹理采样参数_TextureSampleParameter2D.md)
