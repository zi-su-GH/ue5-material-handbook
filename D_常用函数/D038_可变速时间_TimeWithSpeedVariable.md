# D038 · 可变速时间 TimeWithSpeedVariable

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/TimeWithSpeedVariable`
> 目录 `Engine_MaterialFunctions02/Math` · 2 入 2 出 · 7 个内部节点
> 引擎描述：Time multiplied by speed with an option to use the remainder or time itself.
> 入选依据：入度 14

---

## 1. 用途

时间乘速度，可选回绕。`Time` 节点的加强版，长跑项目必须用它避免精度下降。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Speed` | Scalar | — | — |
| `Time` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Time` | — |
| `Frac Time` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
