# A28 · 场景深度 SceneDepth

> 路径 `/Script/Engine.MaterialExpressionSceneDepth` · 分组 场景与深度 · 输出 1 个
> 一句话：读深度缓冲里那个像素的值，做软边、水深、雾效的基础。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

读场景深度缓冲：屏幕上某个位置最近的不透明表面离相机多远。

它的价值在于「当前像素与背后物体的距离差」。半透明材质里，这个差值是软边、水深、雾、溶解一切地面效果的基础。

不接 `UVs` 时读的是当前像素自己的深度，这在多数场合没用——真正有用的是读**旁边**位置的深度做比较。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `UVs` | 采样用的屏幕 UV。不接用当前像素 |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

| 引脚 | 说明 |
|---|---|
| `R` | `Float1`，深度值 |

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

面板有深度比较函数等设置（`Depth Function`），具体枚举值未实读。

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：水面软边。** `SceneDepth` 减 `PixelDepth`，接 `Saturate` 或 `SmoothStep`，得到「水体厚度」。薄的边缘透明、厚的中心不透明。

**配法二：深度淡出。** 玩家贴近物体时让物体淡出，避免穿模。`SceneDepth` 与相机距离比较。

**配法三：雾效。** 深度差映射成雾浓度，接 Emissive 加不透明度。

**配法四：溶解遮罩。** 按深度差决定哪里溶解，做「靠近障碍物时消失」的效果。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**深度是非线性的。** 深度缓冲存的不是线性距离，近处精度高远处低。直接用来做插值会得到不均匀的结果，要转线性得用 `PixelDepth`。

**在 UI 域和 Post Process 域下行为不同。** UI 材质根本没有场景深度，读了是 0。

**它读不到半透明物体。** 深度缓冲只记不透明表面。读半透明物体的深度是不可能的，这是渲染管线的限制不是节点问题。

**移动端可能不支持。** 部分移动平台关闭了深度读取，材质会退回默认值。上真机前确认。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 在 UI 或后处理域里用了吗？那里读不到场景深度。
2. 深度是非线性的，需要转成距离吗？用 `PixelDepth`。
3. 目标平台支持深度读取吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionSceneDepth` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 场景与深度 |
| 输入引脚 | `UVs` |
| 输出引脚 | `R` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A29 像素深度 PixelDepth](A29_像素深度_PixelDepth.md)
- [A13 限幅 Clamp](A13_限幅_Clamp.md)

</details>

<!-- footer-index -->

---

> **编号 A28** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A27 BreakMaterialAttributes](A27_拆解材质属性_BreakMaterialAttributes.md) ｜ 下一篇 [A29 PixelDepth](A29_像素深度_PixelDepth.md)
