# E349 · MatLayerBlend_ReplaceNormals

> 路径 `/Engine/Functions/MaterialLayerFunctions/MatLayerBlend_ReplaceNormals`
> 目录 `MaterialLayerFunctions` · 2 入 1 出 · 5 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 2 个输入（`Material`、`Normal`），输出 1 个（`Result`），内部 5 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Material` | Material_Attributes | — | — |
| `Normal` | Vector3 | — | Defaults to a flat tangent space normal. (0,0,1) |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | MaterialAttributes |

## 4. 内部构成

内部节点 5 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
