# D005 · 程序化圆角矩形 GeneratedRoundRect

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/GeneratedRoundRect`
> 目录 `Engine_MaterialFunctions01/Gradient` · 5 入 1 出 · 20 个内部节点
> 引擎描述：Draws a box in 2D Space. Controls for size and falloff.
> 入选依据：目录 Gradient 全收

---

## 1. 用途

在 UV 空间画一个带圆角的矩形，尺寸与圆角可调。UI 图标底板、圆角高亮框。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `UV Coords` | Vector2 | — | The Position Coordinates to measure the box. Default is World Position and can be left default in most cases. |
| `Box Dimensions` | Vector2 | — | Width and Height of the box |
| `CornerRadius` | Scalar | — | Falloff of the edge gradient in units. |
| `Center` | Vector2 | — | The Center Point location of the box |
| `Sharpness` | Scalar | — | The Center Point location of the box |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
