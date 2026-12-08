# B001 · 常量 Constant

> 路径 `/Script/Engine.MaterialExpressionConstant` · 分组 常量与字面量 · 输出 1 个 Float1
> 一句话：一个写死的单精度浮点数，接什么都行。
> 数据源：类路径 / 父类 = 反射实读（高）；分组 = 语义归纳（中）；中文名 = 术语表机译（中）；解释与坑 = 人工经验（中低）。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

供应一个固定标量。最常见的三个去处：接粗糙度、接金属度、接某个数学节点的空引脚。

它和 `ScalarParameter` 的区别只有一点：常量在实例里改不了。项目里如果这个值将来要调，一开始就该用参数——这是材质库里最多的一类返工。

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

1. 这个值将来要不要在实例里调？要 → 换 `ScalarParameter`。
2. 接的是粗糙度还是金属度？粗糙度 1 是纯哑光，金属度 1 是纯金属，两者都别随手填 1。
3. 接了没反应，是值为 0 还是引脚没连上？先看面板数值。

---

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionConstant` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 常量与字面量 |
| 引擎菜单分类 | `Constants`（语义归纳，未实读） |
| 输入引脚 | 无 |
| 输出引脚 | 1 个，`Float1` |
| 可信度 | 类路径 / 父类 = 高；分组 = 中；解释 = 中低 |

</details>

<!-- footer-index -->

---

> **编号 B001** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 — ｜ 下一篇 B002 Constant2Vector