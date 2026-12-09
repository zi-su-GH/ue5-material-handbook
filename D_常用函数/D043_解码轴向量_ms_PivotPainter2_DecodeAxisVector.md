# D043 · 解码轴向量 ms_PivotPainter2_DecodeAxisVector

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_DecodeAxisVector`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 1 入 1 出 · 5 个内部节点
> 引擎描述：Transforms Pivot Painter 2.0's local space vector info into world space vectors.
> 入选依据：入度 2

---

## 1. 用途

Pivot Painter 2 配套：把局部空间向量解码回世界空间。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Axis Vector RGB` | Vector3 | — | Input RGB vector information from a Pivot Painter 2 texture that output those values. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | The input axis vector information has now been transformed to world space. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
