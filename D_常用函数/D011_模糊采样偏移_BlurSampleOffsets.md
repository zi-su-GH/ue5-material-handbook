# D011 · 模糊采样偏移 BlurSampleOffsets

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/BlurSampleOffsets`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 1 入 8 出 · 25 个内部节点
> 引擎描述：Multiplies an input offset by a number of 2d vectors.
> 入选依据：入度 5

---

## 1. 用途

一次输出多个 2D 偏移向量，给模糊采样用。8 个输出对应 8 个方向的采样点，省掉手接一堆 `Add`。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `OffsetAmount` | Vector2 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `0,1` | — |
| `1,0` | — |
| `0,-1` | — |
| `-1,0` | — |
| `-.5,.5` | — |
| `.5,.5` | — |
| `.5,-.5` | — |
| `-.5,-.5` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
