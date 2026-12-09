# D056 · 时域抖动 DitherTemporalAA

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/DitherTemporalAA`
> 目录 `Engine_MaterialFunctions02/Utility` · 2 入 1 出 · 16 个内部节点
> 引擎描述：Stipple pattern/Dither  in screen space and time to work well with TemporalAA for things like masked translucency or anisotropic materials
> 入选依据：入度 2

---

## 1. 用途

屏幕空间 + 时间维度的抖动图案，做半透明抖动（TAA 下平滑）代替真透明。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Alpha Threshold` | Scalar | — | — |
| `Random` | Scalar | — | 0=no random 1:random(default) |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
