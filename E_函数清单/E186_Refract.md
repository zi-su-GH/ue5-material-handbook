# E186 · Refract

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/Refract`
> 目录 `Engine_MaterialFunctions02/Math` · 3 入 1 出 · 20 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 3 个输入（`RatioOfIndicesOfRefraction`、`IncidenceVector`、`Normal`），输出 1 个（`Result`），内部 20 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `RatioOfIndicesOfRefraction` | Scalar | — |
| `IncidenceVector` | Vector3 | — |
| `Normal` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 20 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
