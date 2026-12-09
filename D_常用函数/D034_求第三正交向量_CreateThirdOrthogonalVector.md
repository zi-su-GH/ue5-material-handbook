# D034 · 求第三正交向量 CreateThirdOrthogonalVector

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/CreateThirdOrthogonalVector`
> 目录 `Engine_MaterialFunctions02/Math` · 2 入 3 出 · 13 个内部节点
> 引擎描述：Takes two vectors and generates a third orthogonal vector from them. It also ensures that all of the vectors are orthogonal to each other.  The first vectors directon is favored over the second.
> 入选依据：入度 11

---

## 1. 用途

给两个向量算出与它们都垂直的第三个，构成正交基。法线空间重建。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Vector1` | Vector3 | — | — |
| `Vector2` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Vector1` | — |
| `Vector2` | — |
| `Vector3` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
