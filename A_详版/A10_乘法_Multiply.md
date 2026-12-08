# A10 · 乘法 Multiply

> 路径 `/Script/Engine.MaterialExpressionMultiply` · 分组 算术与数学 · 输出 1 个
> 一句话：两路相乘；调亮度、控强度、做遮罩都靠它。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

把两路值相乘。

材质里它的主要用途不是数学，是「调制」：颜色乘强度、遮罩乘颜色、贴图乘顶点色。乘 0 变黑，乘 1 不变，乘 0.5 减半——这三个行为覆盖了九成用法。

和 `Add` 一起是材质图里数量最多的两个节点。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `A` | 第一路。未接时取 `ConstA` |
| `B` | 第二路。未接时取 `ConstB` |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型跟随 A / B 中较宽的那个。标量乘三通道是广播，不会丢通道。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `ConstA` | Float | `0.0` | A 未接时用这个值。默认 0，**乘出来是黑** |
| `ConstB` | Float | `1.0` | B 未接时用这个值。默认 1，等于不变 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：颜色 × 强度。** `VectorParameter`（颜色）× `ScalarParameter`（强度）→ Emissive。自发光的标准写法，颜色和亮度分开调。

**配法二：贴图 × 顶点色。** `TextureSample` 的 `RGB` × `VertexColor` → Base Color。做程序化上色、植被随风变色。

**配法三：遮罩 × 颜色。** 灰度遮罩 × 颜色 = 只在遮罩区域出颜色。做脏迹、磨损、局部发光。

**配法四：压暗。** 颜色 × 0.2 得到暗色版本，不用另存一张暗色贴图。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**A 端默认 0，B 端默认 1——只接 B 会全黑。** 实读 `ConstA = 0.0`、`ConstB = 1.0`。只接了 B，等于 0 × B = 0。这个不对称很容易踩。

**乘法会让高光过曝。** 颜色乘颜色，两个 0.8 相乘是 0.64，看着没问题；但乘完再乘强度，很容易超过 1，在 HDR 里会溢出成纯白块。

**乘负值会翻转。** 遮罩里如果有负值（比如从 `DotProduct` 来的），乘出来颜色为负，被截到 0。前面加 `Saturate` 或 `Abs`。

**别用它替代 `Lerp`。** 想做「A 到 B 的渐变」，乘法做不到，那是插值的活。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 两个输入都接了吗？只接一个的时候，另一个的默认值是 0 还是 1。
2. 结果过曝了吗？乘完的值超过 1 就是过曝。
3. 乘数里有负数吗？有就考虑先 `Saturate`。

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionMultiply` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 算术与数学 |
| 输入引脚 | `A`、`B` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A11 加法 Add](A11_加法_Add.md)
- [A12 幂 Power](A12_幂_Power.md)
- [A05 标量参数 ScalarParameter](A05_标量参数_ScalarParameter.md)

</details>

<!-- footer-index -->

---

> **编号 A10** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A09 Panner](A09_平移UV_Panner.md) ｜ 下一篇 [A11 Add](A11_加法_Add.md)
