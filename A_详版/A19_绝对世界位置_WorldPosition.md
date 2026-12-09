# A19 · 绝对世界位置 WorldPosition

> 路径 `/Script/Engine/MaterialExpressionWorldPosition` · 分组 坐标与空间 · 输出 3 个引脚（XYZ / XY / Z）
> 一句话：当前像素在世界空间的位置，做世界对齐贴图和高度混合的基础。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

输出当前像素在世界空间的三维坐标，单位是厘米。

三个输出引脚是它的实用之处：`XYZ` 给完整坐标，`XY` 只要水平位置（做俯视投影贴图），`Z` 只要高度（做高度渐变、雪线、水深）。

世界对齐贴图（不随物体旋转的纹理）、三平面映射、高度混合、全局渐变都从这里开始。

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

| 引脚 | 说明 |
|---|---|
| `XYZ` | `Float3`，完整世界位置 |
| `XY` | `Float2`，水平面位置（丢 Z） |
| `Z` | `Float1`，高度 |

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

无面板可编辑属性。

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：世界对齐贴图。** `WorldPosition` 的 `XY` 接采样节点的 UV（先除一个缩放系数），贴图固定在世界里，物体移动时贴图不跟着动。

**配法二：高度渐变。** `Z` 接 `Clamp` 或 `SmoothStep`，做「物体底部到顶部」的渐变。做脏迹、雪、苔藓。

**配法三：三平面映射。** `XYZ` 拆成三组接三张采样，按法线权重混合。复杂模型上做无 UV 贴图。

**配法四：距离计算。** `WorldPosition` 减 `CameraPositionWS` 再 `Length`，得到像素到相机的距离。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**精度问题。** UE5 用大世界坐标，世界位置是双精度，接进单精度的普通数学节点会掉精度。远处物体做世界对齐贴图会抖。解法：先减去物体原点或相机位置，把数值压小再运算。

**单位是厘米。** 想做「每米重复一次」的贴图，除数要写 100，不是 1。

**`XY` 丢掉高度，同一垂直线上所有像素采样同一个点。** 做墙面的世界贴图会看到垂直拉伸，这是预期行为。

**物体移动时世界坐标变，贴图会「滑」。** 这正是世界对齐的含义。要贴图跟着物体走，用 `LocalPosition` 或 `TextureCoordinate`。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 运算前压小数值了吗？远处的抖动是精度问题。
2. 单位是厘米，缩放系数算对了吗？
3. 要贴图跟着物体动，还是固定在世界里？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine/MaterialExpressionWorldPosition` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 坐标与空间 |
| 输入引脚 | 无 |
| 输出引脚 | `XYZ`、`XY`、`Z` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A20 顶点法线 VertexNormalWS](A20_顶点法线_VertexNormalWS.md)
- [A04 菲涅尔 Fresnel](A04_菲涅尔_Fresnel.md)

</details>

<!-- footer-index -->

---

> **编号 A19** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A18 Time](A18_时间_Time.md) ｜ 下一篇 [A20 VertexNormalWS](A20_顶点法线_VertexNormalWS.md)
