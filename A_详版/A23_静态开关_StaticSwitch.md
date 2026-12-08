# A23 · 静态开关 StaticSwitch

> 路径 `/Script/Engine/MaterialExpressionStaticSwitch` · 分组 流程控制 · 输出 1 个
> 一句话：编译期二选一，选中的那一路会被编译，另一路整个消失。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

编译期二选一：`Value` 为真走 `True` 路，为假走 `False` 路。

与 `If` 的本质区别是「编译期消除」——没被选中的那一路不参与编译，不产生任何指令。所以它是唯一能真正「关掉」一段复杂运算的方式。

做功能开关（是否需要细节法线、是否启用某种效果）时用它。配合 `StaticSwitchParameter`，美术能在实例上开关，代价是重编译。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `True` | Value 为真时返回的值 |
| `False` | Value 为假时返回的值 |
| `Value` | 开关条件。未接时取 `DefaultValue` |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型跟随被选中的那一路。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `DefaultValue` | Bool | `False` | `Value` 未接时用的开关值 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：功能开关。** `Value` 接 `StaticSwitchParameter`，`False` 路接简单版本、`True` 路接复杂版本。不需要效果时整段逻辑不编译。

**配法二：平台差异化。** `Value` 接 `FeatureLevelSwitch` 的输出，高端机走复杂路径，低端机走简单路径。

**配法三：调试开关。** `Value` 接 `StaticBool`，临时切到纯色显示排查问题。

**配法四：关掉昂贵节点。** 某个噪声采样只在特定情况下需要，用 `StaticSwitch` 包住，不用时零开销。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**两路都要接，不然编译错误或空值。** 与 `If` 不同，`StaticSwitch` 的两路是必填的，缺一路会报错。

**`Value` 必须是静态的。** 它不能接运行时会变的值（比如 `Time` 或贴图采样），接了引擎会警告并退化成固定值。

**切换会重编译。** 实例上切这个开关，整个材质重新编译。一个材质里超过 3 个静态开关，变体数量会爆炸。

**`Value` 未接时用 `DefaultValue`，默认是 False。** 实读确认。所以不接 `Value` 的静态开关永远走 `False` 路。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 两路都接了吗？
2. `Value` 是静态的吗？运行时变的值不能用。
3. 这个开关真的需要吗？变体数量算过了吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine/MaterialExpressionStaticSwitch` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 流程控制 |
| 输入引脚 | `True`、`False`、`Value` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A22 条件 If](A22_条件_If.md)
- [A05 标量参数 ScalarParameter](A05_标量参数_ScalarParameter.md)

</details>

<!-- footer-index -->

---

> **编号 A23** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A22 If](A22_条件_If.md) ｜ 下一篇 [A24 Custom](A24_自定义HLSL_Custom.md)
