# A13 · 限幅 Clamp

> 路径 `/Script/Engine.MaterialExpressionClamp` · 分组 算术与数学 · 输出 1 个
> 一句话：把值夹在上下限之间，超出部分直接切掉。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

把输入夹在 Min 和 Max 之间，小于下限取下限，大于上限取上限。

默认就是 0–1，也就是最常用的「钳到合法范围」。做颜色、遮罩、粗糙度时，源头可能算出负数或超过 1，中间夹一个 Clamp 是标准做法。

它和 `Saturate` 的关系：`Saturate` 就是 `Clamp(0, 1)`，专用节点，编译出来更省。只需要 0–1 就用 `Saturate`，需要别的范围才用 `Clamp`。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `None` | 待限幅的值。引脚显示名就是 `None`，即无名主输入 |
| `Min` | 下限。未接时取 `MinDefault` |
| `Max` | 上限。未接时取 `MaxDefault` |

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
| `MinDefault` | Float | `0.0` | 下限默认值 |
| `MaxDefault` | Float | `1.0` | 上限默认值 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：钳颜色。** 运算结果接 `None`，Min/Max 用默认 0–1，输出接 Base Color。防止 HDR 溢出或负值。

**配法二：钳粗糙度。** 粗糙度算出来可能是负数（贴图减偏移），夹到 0.04–1 之间，避免完全镜面。

**配法三：自定义范围。** Min 填 −1、Max 填 1，保留有符号的中间值。做法线扰动时常见。

**配法四：钳 UV。** UV 接 `None`，0–1 之间，做「不重复」的采样（边缘拉伸而不是平铺）。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**Min 大于 Max 时行为异常。** 引擎不会报错，结果是一团混乱的值。填反了很难发现。

**它不做平滑，是硬切。** 超出部分直接被截断，视觉上是色块边缘。要平滑过渡用 `SmoothStep` 或 `Power`。

**`Saturate` 比它省。** 只要 0–1 就用 `Saturate`，编译器能识别成 saturate 指令（GPU 原生支持），`Clamp` 未必。

**夹在中间会丢信息。** 把 HDR 值夹到 1 之后，后续再加亮度无法恢复。要保留动态范围就别夹，或者夹在上限更高的地方。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. Min 和 Max 填反了吗？
2. 只需要 0–1 吗？是的话换 `Saturate`。
3. 这里该硬切还是平滑过渡？平滑用 `SmoothStep`。

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionClamp` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 算术与数学 |
| 输入引脚 | `None`、`Min`、`Max` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A11 加法 Add](A11_加法_Add.md)
- [A12 幂 Power](A12_幂_Power.md)

</details>

<!-- footer-index -->

---

> **编号 A13** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A12 Power](A12_幂_Power.md) ｜ 下一篇 [A14 OneMinus](A14_一减_OneMinus.md)
