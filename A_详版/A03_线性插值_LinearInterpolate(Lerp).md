# A03 · 线性插值 LinearInterpolate(Lerp)

> 路径 `/Script/Engine.MaterialExpressionLinearInterpolate` · 分组 算术与数学 · 输出 1 个，类型跟随输入
> 一句话：按 Alpha 在 A 和 B 之间取中间值；面板上显示的名字是 `Lerp`。
> 材质图里最高频的节点，也是最容易被当成「混合万金油」用错的地方。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

在 A 和 B 之间做线性插值：Alpha 为 0 出 A，为 1 出 B，0.5 出中值。

它的类型是**跟着输入走的**：A 接 `Float1` 就出标量，接 `Float3` 就出三通道。同一个节点能混颜色、混粗糙度、混法线，这是它到处都在的原因。

**什么时候别用它**：做图层混合（Photoshop 那种叠加/正片叠底），用 composite 组的 `Blend`；做条件选择（非此即彼），用 `If` 或 `Step`。用 Lerp 硬做条件会让编译器生成无谓的插值指令。

---

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 类型 | 说明 |
|---|---|---|
| `A` | 任意 | Alpha = 0 时的值 |
| `B` | 任意 | Alpha = 1 时的值 |
| `Alpha` | `Float1` | 插值权重。0–1 之间是插值，超出范围是**外插**，不报错 |

A 和 B 的类型可以不同，引擎按较宽的那个做转换。标量接一个、三通道接一个，结果会是三通道（标量广播）。

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型跟随 A / B 中较宽的那个。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `ConstA` | `Float` | `0.0` | A 未接时用这个值 |
| `ConstB` | `Float` | `1.0` | B 未接时用这个值 |
| `ConstAlpha` | `Float` | `0.5` | Alpha 未接时用这个值——**是中值，不是 0** |

`ConstA` / `ConstB` 是标量，只在对应引脚空着时生效。想用非标量的默认值，必须接一个常量节点。

---

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：遮罩混两色。** A 接色一，B 接色二，Alpha 接遮罩贴图的 `R`。这是本节点最标准的用法，比用两个 `Multiply` 加一个 `Add` 省指令。

**配法二：参数化明暗。** A 接基础色，B 接 `Multiply`（基础色 × 0.2），Alpha 接一个 `ScalarParameter`（叫 `Darkness`）。一个滑杆控制压暗程度。

**配法三：时间驱动的渐变。** Alpha 接 `Sine(Time × Speed)` 的输出再 `Saturate`。做出呼吸、脉冲效果。注意 `Sine` 输出是 -1 到 1，不 `Saturate` 就会前后外插。

**配法四：三通道分别插值。** A/B 接 `Float3`，Alpha 接 `Float3`（三个不同权重），出来的每个通道按各自的权重插值。做颜色通道分别调节时用。

---

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**Alpha 忘了接，结果是中值。** 默认 `ConstAlpha = 0.5`，不是 0。所以「忘了接 Alpha」的表现不是「纯 A」，而是「A 和 B 各一半」——比纯 A 更难看出来。

**Alpha 超出 0–1 会外插。** 接 `Sine` 或 `DotProduct` 的输出，值域是 -1 到 1，直接接进来两端会过冲：颜色可能变负（被截到 0），粗糙度可能超过 1。中间加个 `Saturate` 或 `Clamp`。

**当成条件分支用会浪费。** `Lerp(A, B, Step(0.5, X))` 看起来像 if-else，实际编译器仍然生成插值，而且 Step 本身也有指令。真要分支且条件是静态的，用 `StaticSwitch`，那个是真的编译期消除。

**类型不匹配时静默转换。** A 接 `Float4`、B 接 `Float3`，B 的第四通道补 1，出来的 Alpha 会在 1 和 A 的原值之间插值。看着没问题，实际 Alpha 一直在变。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. Alpha 真的接了吗？没接就是 0.5，不是 0。
2. Alpha 的值域在 0–1 吗？接了周期函数或点积就要补 `Saturate`。
3. 这个场景真的需要插值，还是需要分支？静态条件用 `StaticSwitch`。

---

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionLinearInterpolate` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 算术与数学 |
| 引擎菜单分类 | `Math`、`Utility`（MCP 实读，两处都列） |
| 输入引脚 | `A`、`B`、`Alpha` |
| 输出引脚 | 1 个，类型跟随输入 |
| 可编辑属性 | `ConstA`（默认 0.0）、`ConstB`（默认 1.0）、`ConstAlpha`（默认 0.5） |
| 可信度 | 引脚 / 属性 / 菜单分类 = 高；坑与配法 = 中低 |

---

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A01 Constant3Vector](A01_常量三通道_Constant3Vector.md) —— 正文「A 接色一，B 接色二」，见 §3 配法一
- [A02 TextureSample](A02_纹理采样_TextureSample.md) —— 正文「Alpha 接遮罩贴图的 `R`」，见 §3 配法一
- [B077 Blend](../B_基础版/B077_混合_Blend.md) —— 正文「用 composite 组的 `Blend`」，见 §1
- A18 Time —— 正文「Alpha 接 `Sine(Time × Speed)`」，见 §3 配法三
- A23 StaticSwitch —— 正文「用 `StaticSwitch`」，见 §4.1

</details>

<!-- footer-index -->

---

> **编号 A03** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A02 TextureSample](A02_纹理采样_TextureSample.md) ｜ 下一篇 [A04 Fresnel](A04_菲涅尔_Fresnel.md)