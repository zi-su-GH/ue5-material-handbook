# E181 · MulM4V4

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/MulM4V4`
> 目录 `Engine_MaterialFunctions02/Math` · 5 入 1 出 · 16 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 5 个输入（`MatrixRow1`、`MatrixRow3`、`MatrixRow4`、`MatrixRow2`、`Vector`），输出 1 个（`Result`），内部 16 个节点，调用了 `MakeFloat4`。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `MatrixRow1` | Vector4 | — |
| `MatrixRow3` | Vector4 | — |
| `MatrixRow4` | Vector4 | — |
| `MatrixRow2` | Vector4 | — |
| `Vector` | Vector4 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 16 个；调用了 `MakeFloat4`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
