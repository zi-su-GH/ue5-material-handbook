# B077 · 色块 Blend

> 路径 `/Script/Engine.MaterialExpressionBlend` · 分组 混合与合成 · 输出 1 个，类型跟随输入
> 一句话：按 Alpha 把 B 叠在 A 上，混合模式可选（叠加、滤色、正片叠底等）。
> 数据源：类路径 / 父类 = 反射实读（高）；分组 = 语义归纳（中）；中文名 = 术语表机译（中）；解释与坑 = 人工经验（中低）。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

图层式混合。和 `LinearInterpolate` 的区别：Lerp 只有线性插值一种方式，`Blend` 能选叠加、滤色、正片叠底、差值那一整套 Photoshop 混合模式。

做「贴花压在基础色上」「污渍叠在材质表面」这类效果时用它。单纯的 0–1 渐变混合用 `LinearInterpolate` 更省——`Blend` 内部有模式分支。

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

1. 真的需要混合模式吗？只要线性插值就用 `LinearInterpolate`。
2. Alpha 是从遮罩来的还是从颜色亮度来的？从亮度来要先去饱和或取通道。
3. 混合模式和美术在 Photoshop 里用的是同一个吗？「叠加」在两边语义一致，但颜色空间不一定一致。

---

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionBlend` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 混合与合成 |
| 引擎菜单分类 | 未实读 |
| 输入引脚 | 未实读 |
| 输出引脚 | 1 个，类型跟随输入 |
| 可信度 | 类路径 / 父类 = 高；分组 = 中；解释 = 中低 |

</details>

<!-- footer-index -->

---

> **编号 B077** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 B076 TransformPosition ｜ 下一篇 B078 Burn