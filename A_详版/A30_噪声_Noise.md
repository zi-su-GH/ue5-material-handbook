# A30 · 噪声 Noise

> 路径 `/Script/Engine/MaterialExpressionNoise` · 分组 三角与噪声 · 输出 1 个
> 一句话：程序化噪声，给表面加不规则变化；一个节点顶一张贴图。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

程序化生成噪声，不依赖贴图。

做污渍、云、岩石纹理、水面扰动、有机形状的遮罩。它比采样贴图省一个采样器槽位，也比贴图灵活（无限分辨率、可随距离变化）。

代价是不便宜：每像素算噪声，`Levels` 高的时候开销明显。能烘焙成贴图的场合，烘焙通常更快。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `World Position` | 计算噪声用的位置。不接用像素的世界坐标 |
| `FilterWidth` | 滤波宽度，控制高频细节的衰减。不接按默认算 |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，`Float1`，值域由 `OutputMin` / `OutputMax` 决定。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `Scale` | Float | `1.0` | 噪声尺度。越大越细碎 |
| `Quality` | Int | `1` | 质量档位（0–3，数字越大越精细也越贵） |
| `NoiseFunction` | 枚举 | `Simplex Texture` | 噪声算法 |
| `Turbulence` | Bool | `True` | 是否叠加多倍频（湍流） |
| `Levels` | Int | `6` | 倍频层数。越大细节越多 |
| `OutputMin` | Float | `-1.0` | 输出下限 |
| `OutputMax` | Float | `1.0` | 输出上限 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：污渍遮罩。** `Scale` 调到 4–8，输出接 `SmoothStep` 当遮罩，做脏迹、锈迹。

**配法二：扰动法线。** 噪声乘一个小系数加进 Normal，做粗糙表面的细节起伏。

**配法三：水面扰动。** 噪声接 `BumpOffset` 或 UV 偏移，做水面波纹。配 `Panner` 让噪声动起来。

**配法四：有机遮罩。** `Turbulence` 打开、`Levels` 调高，得到自然的斑驳感。做苔藓、腐蚀。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**输出范围是 −1 到 1，不是 0 到 1。** 实读 `OutputMin = -1`、`OutputMax = 1`。直接当遮罩用，一半的值是负数被截成 0。先映射到 0–1（乘 0.5 加 0.5）。

**`Levels` 默认 6 已经不便宜。** 每层是一次噪声采样，6 层就是 6 次。做远景材质时降到 2–3。

**它默认按世界坐标算，物体移动时噪声会「滑」。** 想让噪声跟着物体走，`World Position` 接 `ObjectPositionWS` 或 `LocalPosition`。

**`Quality` 的数字不是越大越好。** 高档位在某些平台上开销翻倍，而视觉差别很小。默认 1 通常是瓶颈和质量的平衡点。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 映射到 0–1 了吗？默认输出有负值。
2. `Levels` 是多少？远景材质降到 2–3。
3. 噪声该跟着物体走还是固定在世界里？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine/MaterialExpressionNoise` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 三角与噪声 |
| 输入引脚 | `World Position`、`FilterWidth` |
| 输出引脚 | `（无名）` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A19 世界位置 WorldPosition](A19_绝对世界位置_WorldPosition.md)
- [A09 平移UV Panner](A09_平移UV_Panner.md)
- [A13 限幅 Clamp](A13_限幅_Clamp.md)

</details>

<!-- footer-index -->

---

> **编号 A30** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A29 PixelDepth](A29_像素深度_PixelDepth.md) ｜ 下一篇 —
