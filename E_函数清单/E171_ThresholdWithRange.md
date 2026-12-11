# E171 · ThresholdWithRange

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Masking/ThresholdWithRange`
> 目录 `Engine_MaterialFunctions02/Masking` · 4 入 1 出 · 26 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 4 个输入（`ThresholdValue`、`ThresholdRange`、`Alpha`、`TwoSidedThreshold`），输出 1 个（`Result`），内部 26 个节点，调用了 `LinearGradient`。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `ThresholdValue` | Scalar | — |
| `ThresholdRange` | Scalar | — |
| `Alpha` | Scalar | — |
| `TwoSidedThreshold` | Static_Bool | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 26 个；调用了 `LinearGradient`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
