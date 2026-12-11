# E067 · ConvertFromDiffSpec

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Shading/ConvertFromDiffSpec`
> 目录 `Engine_MaterialFunctions01/Shading` · 2 入 3 出 · 21 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 2 个输入（`DiffuseColor`、`SpecularColor`），输出 3 个（`BaseColor`、`Metallic`、`Specular`），内部 21 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `DiffuseColor` | Vector3 | — |
| `SpecularColor` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `BaseColor` | Float（任意） |
| `Metallic` | Float（任意） |
| `Specular` | Float（任意） |

## 4. 内部构成

内部节点 21 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
