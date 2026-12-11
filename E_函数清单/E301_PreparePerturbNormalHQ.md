# E301 · PreparePerturbNormalHQ

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Procedurals/PreparePerturbNormalHQ`
> 目录 `Engine_MaterialFunctions03/Procedurals` · 1 入 4 出 · 13 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 1 个输入（`Value`），输出 4 个（`Value one pixel right`、`Value`、`Value one pixel down`、`FilterWidth`），内部 13 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Value` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Value one pixel right` | Float（任意） |
| `Value` | Vector3 |
| `Value one pixel down` | Float（任意） |
| `FilterWidth` | Float（任意） |

## 4. 内部构成

内部节点 13 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
