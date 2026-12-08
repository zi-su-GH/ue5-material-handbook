# A25 · 注释 Comment

> 路径 `/Script/Engine.MaterialExpressionComment` · 分组 工具与组织 · 输出 1 个
> 一句话：图上的方框和文字，不参与编译，纯粹给人看。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

在材质图上画一个带颜色的方框，可以写文字，把一段逻辑圈起来。

用途只有一个：让别人（包括三个月后的自己）看懂这张图在干什么。大材质没有注释框基本没法维护。

它不参与编译，不影响性能，随便用。框的尺寸和颜色在图上拖，不在细节面板里。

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

无输出引脚。它是纯装饰节点。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `Text` | String | `空` | 框里显示的文字 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：圈功能块。** 把「基础色」「细节法线」「边缘光」各自圈一个框，写上名字。图一大，这是唯一能救命的做法。

**配法二：写调试记录。** 把「这里为什么这么做」写进框里，比在别处记文档更容易被看到。

**配法三：标记待办。** 框里写「TODO：换正式贴图」，比口头交代可靠。

**配法四：标注参数来源。** 写清某个参数由蓝图还是实例驱动。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**框会把节点盖住。** 注释框的层级在节点之上，框太大又不透明时会挡住引脚。用半透明颜色。

**框不会跟着节点走。** 移动框里节点时，框不动。反过来移动框会带着里面的节点一起走（这是它唯一的操作便利）。

**`Text` 属性在细节面板，颜色和尺寸在图上。** 两处分别改，容易找不着。

**它不能被复制到另一个材质。** 复制框时有时只复制了框没复制内容，粘贴过去是空的。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 框里的文字说清这段逻辑是干什么的吗？
2. 框挡住引脚了吗？
3. 颜色是不是太不透明了？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionComment` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 工具与组织 |
| 输入引脚 | 无 |
| 输出引脚 | `（无）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A24 自定义 HLSL Custom](A24_自定义HLSL_Custom.md)

</details>

<!-- footer-index -->

---

> **编号 A25** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A24 Custom](A24_自定义HLSL_Custom.md) ｜ 下一篇 [A26 MakeMaterialAttributes](A26_打包材质属性_MakeMaterialAttributes.md)
