# D044 · 解码位置 ms_PivotPainter2_DecodePostion

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_DecodePostion`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 1 入 1 出 · 3 个内部节点
> 引擎描述：Transforms Pivot Painter 2.0's local space position information into world position info.
> 入选依据：入度 2

---

## 1. 用途

Pivot Painter 2 配套：把局部空间位置解码回世界空间。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Position RGB` | Vector3 | — | Insert the RGB values of a texture that contain Pivot Painter 2 “Pivot Position (16-bit)” data. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | The output value is the world space location of each model’s pivot point position as it was captured by Pivot Painter. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
