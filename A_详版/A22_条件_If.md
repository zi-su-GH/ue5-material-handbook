# A22 · 条件 If

> 路径 `/Script/Engine/MaterialExpressionIf` · 分组 流程控制 · 输出 1 个
> 一句话：比 A 和 B 的大小，按结果选三路输出之一；三个输出引脚各是一个比较。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

三路条件选择：比较 A 和 B，按大于、等于、小于选一个返回值。

它是材质里唯一能表达「三分支」的节点。`StaticSwitch` 只有两路，`Step` 是硬阈值，`If` 能区分三种情况。

但它的代价不小：每个 `If` 都是真实的分支指令，GPU 上分支会做两路求值再选（warp 内分支不统一时），密集使用会明显变慢。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `A` | 被比较的值 |
| `B` | 比较基准。未接时取 `ConstB` |
| `A > B` | A 大于 B 时的返回值 |
| `A == B` | 相等时的返回值 |
| `A < B` | A 小于 B 时的返回值 |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，值取自 `A > B` / `A == B` / `A < B` 三个输入中成立的那一路。三个输入未接时分别按 1 / 1 / 0 返回（按节点行为推断，未逐项实读）。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `ConstB` | Float | `0.0` | `B` 未接时用的比较基准。默认 0 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：硬边遮罩。** A 接一个渐变，B 接阈值，`A > B` 填 1、其余填 0。得到硬边遮罩。但做纯二值用 `Step` 更省。

**配法二：三态材质。** 按某个参数的值分三档，每档给不同颜色或粗糙度。做品质等级、磨损阶段。

**配法三：等值检测。** `A == B` 分支接 1，做「某个值正好等于阈值」的检测。注意浮点相等很脆弱，差 0.0001 就不算相等。

**配法四：安全除法。** 除数接近 0 时返回 0，避免除零。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**浮点相等几乎不可靠。** `A == B` 用的是精确比较，两个算出来的 0.5 可能因为精度差一点点而不相等。做等值判断要先量化（乘个系数取整）。

**三路输入不接时有默认返回值，不报错。** 忘记接 `A < B`，那条分支返回 0，看起来像「条件没生效」。

**它比 `Step` + `Lerp` 贵。** 只是想要硬边遮罩的话，`Step` 一个节点就够。`If` 用在真的需要三个不同结果的场合。

**`ConstB` 默认 0。** 只接 A 时，等于「A 大于 0 吗」，不是「A 大于某个有意义的值」。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 三路返回值都接了吗？
2. 只是想要二值遮罩吗？是的话用 `Step`。
3. `A == B` 的判断会不会被浮点精度搞坏？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine/MaterialExpressionIf` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 流程控制 |
| 输入引脚 | `A`、`B`、`A > B`、`A == B`、`A < B` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A23 静态开关 StaticSwitch](A23_静态开关_StaticSwitch.md)
- [A13 限幅 Clamp](A13_限幅_Clamp.md)

</details>

<!-- footer-index -->

---

> **编号 A22** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A21 DotProduct](A21_点积_DotProduct.md) ｜ 下一篇 [A23 StaticSwitch](A23_静态开关_StaticSwitch.md)
