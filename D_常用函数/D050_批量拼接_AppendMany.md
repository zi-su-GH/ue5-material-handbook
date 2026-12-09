# D050 · 批量拼接 AppendMany

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/AppendMany`
> 目录 `Engine_MaterialFunctions02/Utility` · 4 入 3 出 · 10 个内部节点
> 引擎描述：Allows you to quickly append up to 4 scalars in one function
> 入选依据：入度 2

---

## 1. 用途

一次把最多四个标量拼成一个向量，省掉串接多个 `AppendVector`。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `R` | Scalar | — | — |
| `G` | Scalar | — | — |
| `B` | Scalar | — | — |
| `A` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `RG` | — |
| `RGB` | — |
| `RGBA` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
