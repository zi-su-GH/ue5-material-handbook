# D030 · 拆分分量 SplitComponents

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/SplitComponents`
> 目录 `Engine_MaterialFunctions02` · 1 入 4 出 · 8 个内部节点
> 引擎描述：（引擎未填）
> 入选依据：入度 2

---

## 1. 用途

把一个向量拆成四个标量输出。比 `ComponentMask` 少接几次。引擎无描述。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Color` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `RGB` | Passthrough |
| `R` | — |
| `G` | — |
| `B` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
