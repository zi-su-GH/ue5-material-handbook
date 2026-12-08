# A08 · 纹理坐标 TexCoord_TextureCoordinate

> 路径 `/Script/Engine.MaterialExpressionTextureCoordinate` · 分组 纹理与采样 · 输出 1 个
> 一句话：给一个 UV，平铺次数由节点上的两个数值决定。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

输出一套 UV 坐标，平铺次数可调。

不接任何东西，直接出该像素在网格上的 UV。它是「让贴图重复几次」「换到第二套 UV」的唯一入口。

不接它采样节点也能工作（默认用 UV0 平铺一次），所以很多人不用它——直到需要平铺或者换通道。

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

一个无名输出，类型 `Float2`。接采样节点的 UV 输入。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `UTiling` | Float | `1.0` | U 方向平铺次数。2 就是横向铺两遍 |
| `VTiling` | Float | `1.0` | V 方向平铺次数 |
| `CoordinateIndex` | Int | `0` | 用哪一套 UV。0 = UV0，换 UV 通道改这里 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：控制平铺。** `UTiling = 4`、`VTiling = 4`，贴图铺 4×4 次。地砖、墙面、地面都这么调。

**配法二：接 Panner 做流动。** `TextureCoordinate` → `Panner` → 采样节点。流水、传送带、能量流动的标准三件套。

**配法三：换 UV 通道。** 模型有多套 UV（光照图 UV1、细节 UV2），`CoordinateIndex` 改 1 或 2 就切过去。做光照图或第二套细节贴图时用。

**配法四：非等比平铺。** U 填 8、V 填 1，做出横向拉伸的条纹。注意这不是「拉伸贴图」，是「重复 8 次」，视觉上完全不同。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**平铺是乘，不是加。** 填 2 是「两遍」，不是「偏移两个单位」。想要偏移用 `Add` 加在 UV 上。

**CoordinateIndex 填了但模型没有那套 UV。** 结果是一张全 0 的 UV，贴图采样到同一个像素，看起来是一块纯色。查模型有没有 UV1。

**平铺后远处会闪烁。** 平铺次数高 + 贴图没有 mipmap，远处会有摩尔纹。开 mip 或用 `MipValueMode` 手动控。

**它不产生 UV 偏移，只产生缩放。** 想让贴图滚动，必须接 `Panner` 或 `Add`，单靠它做不到。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 平铺次数是想要的吗？1 和 2 的差别很大。
2. `CoordinateIndex` 指的通道，模型上真的有吗？
3. 远处闪的话，贴图开了 mipmap 吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionTextureCoordinate` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 纹理与采样 |
| 输入引脚 | 无 |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A09 平移UV Panner](A09_平移UV_Panner.md)
- [A02 纹理采样 TextureSample](A02_纹理采样_TextureSample.md)
- [A11 加法 Add](A11_加法_Add.md)

</details>

<!-- footer-index -->

---

> **编号 A08** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A07 TextureSampleParameter2D](A07_纹理采样参数_TextureSampleParameter2D.md) ｜ 下一篇 [A09 Panner](A09_平移UV_Panner.md)
