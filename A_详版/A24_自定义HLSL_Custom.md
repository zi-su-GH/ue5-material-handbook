# A24 · 自定义HLSL Custom

> 路径 `/Script/Engine.MaterialExpressionCustom` · 分组 工具与组织 · 输出 1 个
> 一句话：直接写 HLSL 的逃生舱；能做出节点拼不出来的东西，也会把跨平台编译搞坏。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

在材质图里直接写 HLSL。

标准节点拼不出来的数学——特殊的噪声函数、精确的解析解、循环、复杂的分支——只能靠它。它也是性能优化的手段：一段三十个节点拼的运算，可能五行 HLSL 就够。

代价很实在：它绕过材质的节点级优化，跨平台编译时最容易出问题（某些 RHI 不支持某些 HLSL 特性），而且写进去的东西没人能从图上看出意图。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `None` | 默认一个输入，可在面板上加更多，每个有名字 |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个主输出，类型由 `OutputType` 决定（Float1/2/3/4）。可在 `AdditionalOutputs` 里加附加输出。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `Code` | String | `默认有一段注释示例` | HLSL 代码。输入通过引脚名直接引用 |
| `OutputType` | 枚举 | `CMOT_FLOAT3` | 主输出的类型 |
| `Description` | String | `Custom` | 节点标题，显示在图上的名字 |
| `AdditionalOutputs` | Array | `空` | 附加输出引脚，每个有名字和类型 |
| `AdditionalDefines` | Array | `空` | 额外的宏定义 |
| `ShowCode` | Bool | `False` | 是否在节点上直接显示代码 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：单行数学。** 输入 `A`、`B`，代码 `return A * A + B;`，输出接下游。省掉一堆节点。

**配法二：循环。** 累加、卷积这类需要 for 循环的运算，节点做不到，HLSL 可以。注意循环次数要常量。

**配法三：精确的函数。** 某个特定曲线的解析式，用 `pow`、`exp` 直接写，比曲线拟合准。

**配法四：多输出。** 一次计算返回三个值（比如同时算 RGB 和亮度），用 `AdditionalOutputs` 加引脚。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**移动端和主机可能编不过。** 自定义 HLSL 是最容易在目标平台上挂掉的地方。上真机前一定要在目标平台预览着色器。

**默认 `OutputType` 是三通道。** 实读 `CMOT_FLOAT3`。想输出标量要改，不改的话接了标量输入会补通道。

**输入名就是代码里的变量名。** 引脚改名，代码里的引用也要改，否则编译报「未定义标识符」。

**它不参与节点级优化。** 编译器不会优化 HLSL 内部，写 inefficient 的代码就是 inefficient。`pow` 和手写乘法在 GPU 上开销不同，能不用 `pow` 就不用。

**代码里的注释会一直跟着。** 默认代码就是一段注释示例，忘了删就一直在。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 目标平台编过吗？自定义 HLSL 最容易在这挂。
2. `OutputType` 对了吗？默认三通道。
3. 引脚改名后，代码里的变量名改了吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionCustom` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 工具与组织 |
| 输入引脚 | `None` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A25 注释 Comment](A25_注释_Comment.md)
- [A15 通道掩码 ComponentMask](A15_通道掩码_Mask_ComponentMask.md)

</details>

<!-- footer-index -->

---

> **编号 A24** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A23 StaticSwitch](A23_静态开关_StaticSwitch.md) ｜ 下一篇 [A25 Comment](A25_注释_Comment.md)
