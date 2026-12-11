# E147 · RayTracedSphere

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/RayTracedSphere`
> 目录 `Engine_MaterialFunctions02` · 4 入 7 出 · 48 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 4 个输入（`Sphere Position`、`Sphere Radius`、`RayDirection`、`World position`），输出 7 个（`Ray Intersection Position `、`Intersection Surface Normal`、`Ray Hit Bool`、`Intersection End World Position`、`Intersection End Depth `、`0-1 Sphere density` 等），内部 48 个节点，调用了 `MakeFloat3`。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Sphere Position` | Vector3 | — | — |
| `Sphere Radius` | Scalar | — | — |
| `RayDirection` | Vector3 | — | Defaults to Camera Direction |
| `World position` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Ray Intersection Position ` | Float（任意） |
| `Intersection Surface Normal` | Float（任意） |
| `Ray Hit Bool` | Unknown |
| `Intersection End World Position` | Float（任意） |
| `Intersection End Depth ` | Float（任意） |
| `0-1 Sphere density` | Float（任意） |
| `Projected Capture Vector ` | Float（任意） |

## 4. 内部构成

内部节点 48 个；调用了 `MakeFloat3`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
