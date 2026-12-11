# E011 · DiffColorKeyer

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Chromakeying/DiffColorKeyer`
> 目录 `Engine_MaterialFunctions01/Chromakeying` · 6 入 1 出 · 8 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 6 个输入（`GreenScreen`、`KeyColor`、`AlphaThresOffset`、`WeightsRB`、`ClipBW`、`UnPremult`），输出 1 个（`RGBA`），内部 8 个节点。它被 1 个函数调用：`DiffColorKeyerErodeSinglePass`。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `GreenScreen` | Vector3 | — |
| `KeyColor` | Vector3 | — |
| `AlphaThresOffset` | Vector2 | — |
| `WeightsRB` | Vector2 | — |
| `ClipBW` | Vector2 | — |
| `UnPremult` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `RGBA` | Vector4 |

## 4. 内部构成

内部节点 8 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
