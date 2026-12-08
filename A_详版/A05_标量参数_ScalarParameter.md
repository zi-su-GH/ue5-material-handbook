# A05 · 标量参数 ScalarParameter

> 路径 `/Script/Engine.MaterialExpressionScalarParameter` · 分组 参数 · 输出 1 个
> 一句话：一个能在材质实例里改的单浮点数，粗糙度、强度、速度这类值都该用它。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

在材质图上出一个浮点数，值可以在材质实例里改，不用重编译。

它和 `Constant` 的唯一区别就是这一条：常量是死的，参数是活的。做任何将来可能调整的数值——粗糙度、金属度、不透明度强度、UV 速度、边缘光宽度——都该从这里出。

代价是每个参数都会占一点常量缓冲，几十个参数不会明显变慢，但参数面板会变得难用。参数不是越多越好，是「美术真会调的」才值得暴露。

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

一个无名输出，类型 `Float1`。接进多通道输入时自动广播到所有通道。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `ParameterName` | String | `Param` | 参数名。留 `Param` 就等于没命名，同名参数会全部连在一起 |
| `DefaultValue` | Float | `0.0` | 父材质里的值，实例没覆盖时用它 |
| `Group` | Name | `None` | 实例面板里的分组名。不填就堆在默认组 |
| `SortPriority` | Int | `32` | 组内排序，越小越靠前 |
| `SliderMin` | Float | `0.0` | 滑杆下限 |
| `SliderMax` | Float | `0.0` | 滑杆上限 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：直接接表面属性。** 输出接 Roughness 或 Metallic。实例里拉滑杆，模型表面立刻变，不用等编译。

**配法二：当强度倍率。** 任何颜色或效果乘一个 `ScalarParameter`，就是「可调强度」。比在实例里改颜色直观——强度是线性的，颜色不是。

**配法三：配 Lerp 做混合权重。** 接 `LinearInterpolate` 的 Alpha，一个滑杆控制两种材质混多少。注意 Alpha 超出 0–1 会外插，必要时前面加 `Saturate`。

**配法四：组织成组。** `Group` 填 `01_Color`、`02_Surface` 这种带数字前缀的名字，`SortPriority` 按顺序填 10、20、30。实例面板会按这个排，找参数快得多。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**`SliderMin` / `SliderMax` 都是 0 时没有滑杆。** 实读默认就是 0 和 0，新建的标量参数在实例里只显示一个数字框。要滑杆就把范围填上，比如 0–1 或 0–10。

**参数名重名会静默合并。** 两个节点都叫 `Param`，改了其中一个另一个跟着变。这个行为没有警告，材质大了以后极难查。

**默认值改的是父材质，所有实例跟着变。** 想只改一个实例，去实例上覆盖，别动父材质。

**参数名不要用中文和空格。** 参数名会进 shader 常量缓冲，非 ASCII 在部分平台有编码风险。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 这个参数在实例面板里有滑杆吗？没有就是 `SliderMin/Max` 没填。
2. 参数名是不是还在叫 `Param`？重名会合并。
3. 改父材质默认值之前，想清楚会不会影响到已上线的实例。

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionScalarParameter` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 参数 |
| 输入引脚 | 无 |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A06 向量参数 VectorParameter](A06_向量参数_VectorParameter.md)
- [A10 乘法 Multiply](A10_乘法_Multiply.md)
- [A03 线性插值 LinearInterpolate](A03_线性插值_LinearInterpolate%28Lerp%29.md)

</details>

<!-- footer-index -->

---

> **编号 A05** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A04 Fresnel](A04_菲涅尔_Fresnel.md) ｜ 下一篇 [A06 VectorParameter](A06_向量参数_VectorParameter.md)
