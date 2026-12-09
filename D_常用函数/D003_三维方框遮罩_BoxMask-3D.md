# D003 · 三维方框遮罩 BoxMask-3D

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/BoxMask-3D`
> 目录 `Engine_MaterialFunctions01/Gradient` · 4 入 1 出 · 15 个内部节点
> 引擎描述：Draws a box in 3D Space. Controls for size and falloff.
> 入选依据：目录 Gradient 全收

---

## 1. 用途

三维空间的方框，按距离场算衰减。做盒状体积光、立方体发光体。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `A` | Vector3 | — | The Position Coordinates to measure the box. Default is World Position and can be left default in most cases. |
| `B` | Vector3 | — | The Center Point location of the box |
| `Bounds` | Vector3 | — | The bounds of the cube in X Y Z. |
| `Edge Falloff` | Scalar | — | Falloff of the edge gradient in units. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
