# A01 · 常量三通道 Constant3Vector

> 路径 `/Script/Engine.MaterialExpressionConstant3Vector` · 分组 常量与字面量 · 输出 1 个 Float3
> 一句话：给一个写死的三通道值，九成场合在当颜色用。
> 这是最该先学会、也最容易被滥用成技术债的节点。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

给材质图供应一个固定不变的三分量值。没有输入引脚，不依赖任何东西，放下去就有值。

当颜色用时，它是最直接的「这块区域是红的」写法。当向量用时，它给的是方向或坐标偏移，比如一个固定的法线扰动方向。

**什么时候别用它**：只要这个值需要在材质实例里改，就该用 `VectorParameter`。常量进了材质就是编译进去的，改一次要重编译，而且做十个配色变体要复制十个材质。项目里颜色常量泛滥是材质库失控的第一步。

---

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

无。这个节点不接受任何输入，值只能从面板改。

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型 `Float3`（三通道）。接进需要 `Float4` 的输入时第四通道自动补 1，接进 `Float2` 时第三通道被丢弃——都不报错。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `Constant` | `LinearColor`（四分量） | `(0, 0, 0, 0)` | 节点的颜色与输出值。第四分量存着但不参与输出 |

面板上是一个颜色选择器 + 三个数值框。**节点只输出 RGB，Alpha 不参与**——需要四通道就用 `Constant4Vector`。

默认值全 0，也就是纯黑。空着接进 Base Color 出来是黑物体，别以为是材质没编译。

---

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：直接当基础色。** `Constant3Vector` → Base Color。做一个纯色物体时最省事的写法。缺点同上：改色要重编译。

**配法二：当 Lerp 的两端。** 两个 `Constant3Vector` 接 `LinearInterpolate` 的 A 和 B，Alpha 接一张遮罩贴图的 R 通道。这是「用一张遮罩混合两种颜色」的标准写法，比逐像素做数学运算便宜。

**配法三：调亮度。** `Constant3Vector` 乘一个 `ScalarParameter`（比如叫 `Tint`），输出接 Emissive。参数控制整体明暗，颜色保持在常量里。这是少数「常量 + 参数」混用的合理场景。

**配法四：调色板。** 放四五个 `Constant3Vector`，用 `Switch` 或 `If` 按条件选一个输出。做 UI 主题色、道具品质色这类「有限几种固定颜色」的场景比参数数组直观。

---

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**黑色不等于没连。** 默认值是 (0,0,0)，接进 Emissive 完全不发光，接进 Base Color 是纯黑，两种都像「没生效」。先看节点面板上的数值再怀疑连线。

**当参数用会后悔。** 这是最常见的用法错误：美术在材质里放了二十个 Constant3Vector 调色，成品要做换色时只能整体复制材质。一开始就用 `VectorParameter`，代价只是多一个参数条目。

**三通道接四通道输入会补 1。** 接进透明材质的 Base Color 没问题，接进某个等 Alpha 的输入就会变成「全不透明」。需要精确控制 Alpha 时用 `Constant4Vector` 或显式接一个 Alpha。

**改了常量要重编译。** 大材质里改一个常量可能等十几秒。调色阶段先用参数试，定稿再换常量——反了。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 这个颜色将来要不要做变体？要 → 换 `VectorParameter`。
2. 输出的下游需要 Alpha 吗？需要 → 换 `Constant4Vector`。
3. 接上去没变化，是值为 0 还是根本没连上？先看面板数值。

---

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionConstant3Vector` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 常量与字面量 |
| 引擎菜单分类 | `Constants`、`Vectors`（MCP 实读，两处都列） |
| 输入引脚 | 无 |
| 输出引脚 | 1 个，`Float3`，无名称 |
| 可编辑属性 | `Constant`（`LinearColor`，默认 `(0,0,0,0)`） |
| 可信度 | 类路径 / 引脚 / 属性 / 菜单分类 = 高；用途与坑 = 中低 |

---

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- A06 VectorParameter —— 正文「换 `VectorParameter`」，见 §1 与 §4.1
- [A02 TextureSample](A02_纹理采样_TextureSample.md) —— 正文「一张遮罩贴图的 R 通道」，见 §3 配法二
- [A03 LinearInterpolate](A03_线性插值_LinearInterpolate%28Lerp%29.md) —— 正文「接 `LinearInterpolate` 的 A 和 B」，见 §3 配法二

</details>

<!-- footer-index -->

---

> **编号 A01** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 — ｜ 下一篇 [A02 TextureSample](A02_纹理采样_TextureSample.md)