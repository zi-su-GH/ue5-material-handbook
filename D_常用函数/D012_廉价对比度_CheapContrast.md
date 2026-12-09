# D012 · 廉价对比度 CheapContrast

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/CheapContrast`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 2 入 1 出 · 10 个内部节点
> 引擎描述：Cheaply adds contrast similar to pulling in edges in Photoshops Levels tool
> 入选依据：入度 16

---

## 1. 用途

10 个节点实现的对比度调整，`Contrast` 默认 0 表示不变。D001/D002 内部用它算投影权重。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `In` | Scalar | — | — |
| `Contrast` | Scalar | — | 0 is default contrast |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
