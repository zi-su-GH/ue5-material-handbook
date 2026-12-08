# B362 · 重路由 Reroute

> 路径 `/Script/Engine.MaterialExpressionReroute` · 分组 工具与组织 · 输出 1 个，类型跟随输入
> 一句话：连线的中间站，不改变任何值，只让图看起来不那么乱。
> 数据源：类路径 / 父类 = 反射实读（高）；分组 = 语义归纳（中）；中文名 = 术语表机译（中）；解释与坑 = 人工经验（中低）。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

把一根长线截成两段，节点本身原样透传类型和值。用途只有一个：整理连线。

它是编译期完全消除的节点——不产生指令，不影响性能，随便用。图乱的时候先加 Reroute，比重新布局节点快。

跨大段区域连线用 `NamedRerouteDeclaration` / `NamedRerouteUsage` 更好：那对节点有名字，不用把线拉回去。

---

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

> 生成条目，引脚与属性待实读。

---

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

> 生成条目，调参待补。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 这根线是不是跨了大半个图？跨了就用命名重路由，别用普通 Reroute。
2. Reroute 串了四五个以后还能看懂吗？看不懂就加 `Comment` 框。
3. 找「值为什么不对」时，有没有把 Reroute 当成过运算节点？它不改变任何东西。

---

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionReroute` |
| 父类 | `MaterialExpressionRerouteBase` |
| 分组（本工程） | 工具与组织 |
| 引擎菜单分类 | 未实读 |
| 输入引脚 | 1 个，类型跟随上游 |
| 输出引脚 | 1 个，类型跟随输入 |
| 可信度 | 类路径 / 父类 = 高；分组 = 中；解释 = 中低 |

</details>

<!-- footer-index -->

---

> **编号 B362** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 B361 NamedRerouteUsage ｜ 下一篇 —