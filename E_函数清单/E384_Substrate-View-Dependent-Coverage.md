# E384 · Substrate-View-Dependent-Coverage

> 路径 `/Engine/Functions/Substrate/Substrate-View-Dependent-Coverage`
> 目录 `Substrate` · 3 入 2 出 · 14 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 3 个输入（`Thickness`、`Coverage`、`Normal`），输出 2 个（`Thickness`、`Coverage`），内部 14 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Thickness` | Scalar | — |
| `Coverage` | Scalar | — |
| `Normal` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Thickness` | Float（任意） | The resulting thickness. Should be unchanged compare to the input. |
| `Coverage` | Float（任意） | The resulting modified coverage. |

## 4. 内部构成

内部节点 14 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
