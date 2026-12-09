# D013 · S 曲线 SCurve

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/SCurve`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 2 入 1 出 · 27 个内部节点
> 引擎描述：Applies an S curve image adjustment
> 入选依据：入度 2

---

## 1. 用途

把线性值映射成 S 形曲线，暗部更暗、亮部更亮、中间过渡平滑。调色和遮罩柔化都用。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Power` | Scalar | — | — |
| `In` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
