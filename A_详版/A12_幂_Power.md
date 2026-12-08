# A12 · 幂 Power

> 路径 `/Script/Engine.MaterialExpressionPower` · 分组 算术与数学 · 输出 1 个
> 一句话：求幂；调曲线陡缓、做伽马校正、压暗部的常用手段。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

求幂：`Base` 的 `Exp` 次方。

三种用法：调曲线（指数 > 1 压暗中间调，< 1 提亮）、伽马校正（把线性值转成显示值）、做衰减（距离的平方反比之类）。

引脚名是 `Base` / `Exp`，不是 `A` / `B`。从 `Multiply` 旁边拖过来的人会愣一下。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `Base` | 底数。**不叫 `A`** |
| `Exp` | 指数。**不叫 `B`**，未接时取 `ConstExponent` |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型跟随输入。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `ConstExponent` | Float | `2.0` | `Exp` 未接时用的指数。**默认 2，即平方** |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：压暗中间调。** `Base` 接颜色，`Exp` 填 2.2——近似 sRGB 伽马。反过来 `Exp` 填 1/2.2 是解码。

**配法二：做软过渡。** 遮罩接 `Base`，`Exp` 填 3–5，边缘会变陡。做硬边遮罩但不想要 `Step` 那么硬时用。

**配法三：菲涅尔加强。** `Fresnel` 输出接 `Base`，`Exp` 填 2，边缘更集中。比调 Fresnel 自己的 `Exponent` 更可控。

**配法四：距离衰减。** `1 / (距离^2)` 这种物理衰减，用 `Power` 加 `Divide` 搭。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**`Base` 为负会出 NaN。** 负数开非整数次方在 HLSL 里是未定义行为，结果是黑块或噪点。前面加 `Abs` 或 `Saturate`。

**默认指数是 2，不是 1。** 实读 `ConstExponent = 2.0`。接上就平方，颜色立刻变暗变饱和。以为「只是接一下」的人会以为材质坏了。

**`Base` 超过 1 时指数越大越亮。** 幂函数在 0–1 和 1 以上行为相反：0.5^2 = 0.25（变暗），2^2 = 4（变亮）。做颜色时通常值在 0–1，所以印象里「幂就是压暗」。

**它不是 `sqrt`。** 开方用 `SquareRoot` 节点，虽然数学上是 `Power(x, 0.5)`，但专用节点编译出来更省。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. `Base` 可能是负数吗？是就先 `Abs`。
2. 指数填对了吗？默认 2 会平方。
3. 开方用的是 `SquareRoot` 还是 `Power`？前者更省。

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionPower` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 算术与数学 |
| 输入引脚 | `Base`、`Exp` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A10 乘法 Multiply](A10_乘法_Multiply.md)
- [A04 菲涅尔 Fresnel](A04_菲涅尔_Fresnel.md)
- [A13 限幅 Clamp](A13_限幅_Clamp.md)

</details>

<!-- footer-index -->

---

> **编号 A12** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A11 Add](A11_加法_Add.md) ｜ 下一篇 [A13 Clamp](A13_限幅_Clamp.md)
