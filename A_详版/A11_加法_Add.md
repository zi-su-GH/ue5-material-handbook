# A11 · 加法 Add

> 路径 `/Script/Engine.MaterialExpressionAdd` · 分组 算术与数学 · 输出 1 个
> 一句话：两路相加；提亮、叠加、偏移都靠它，但它未接的 B 端默认是 1 不是 0。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

两路相加。

用途有三类：提亮（颜色 + 常量）、叠加（两张图相加）、偏移（UV 或坐标加一个值）。

它最出名的问题是默认值：B 端未接时是 1，不是 0。所以「只接了 A」的加法节点输出是 A + 1，整体亮一档。这个表现不像 bug，像曝光调错了，很难联想过来。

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
| `B` | 第二路。未接时取 `ConstB`——**默认 1，不是 0** |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型跟随较宽的输入。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `ConstA` | Float | `0.0` | A 未接时用这个值 |
| `ConstB` | Float | `1.0` | B 未接时用这个值。**默认 1，只接 A 会得到 A+1** |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：提亮。** 颜色 + 0.2 做加亮。比乘法温和，不会压掉暗部细节。

**配法二：UV 偏移。** `TextureCoordinate` + 一个浮点 → 采样节点。整张贴图平移，不循环。

**配法三：叠加自发光。** 两个自发光效果相加 → Emissive。多个光效叠在一个材质上时用。

**配法四：世界坐标偏移。** `WorldPosition` + `VectorParameter` → World Position Offset。做整体位移、呼吸缩放。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**B 端默认 1，只接 A 就是 A+1。** 实读确认。这是全库最容易踩的默认值坑之一，表现是「整条分支莫名偏亮」。

**加法会溢出。** 两个 0.8 相加是 1.6，超 1 的部分在 LDR 里被截，在 HDR 里变成过曝光斑。想保持在范围内用 `Lerp` 或 `Clamp`。

**颜色相加不等于混合。** 红 + 绿 = 黄，但这不是「混合两种材质」，是通道相加。真正的图层混合用 `Blend`。

**大量加法会让暗部抬起来。** 加法是线性的，黑 0 加 0.1 变 0.1，整个画面的黑都不黑了。压暗部要用乘法或 `Power`。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. B 端接了吗？没接就是 +1。
2. 结果超 1 了吗？超了在 HDR 里会溢出。
3. 这里该用加法还是插值？混合两种东西用 `Lerp`。

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionAdd` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 算术与数学 |
| 输入引脚 | `A`、`B` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A10 乘法 Multiply](A10_乘法_Multiply.md)
- [A13 限幅 Clamp](A13_限幅_Clamp.md)
- [A08 纹理坐标 TextureCoordinate](A08_纹理坐标_TexCoord_TextureCoordinate.md)

</details>

<!-- footer-index -->

---

> **编号 A11** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A10 Multiply](A10_乘法_Multiply.md) ｜ 下一篇 [A12 Power](A12_幂_Power.md)
