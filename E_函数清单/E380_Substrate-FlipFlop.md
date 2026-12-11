# E380 · Substrate-FlipFlop

> 路径 `/Engine/Functions/Substrate/Substrate-FlipFlop`
> 目录 `Substrate` · 4 入 2 出 · 16 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 4 个输入（`F0`、`F90`、`Falloff`、`WorldNormal`），输出 2 个（`Result`、`LerpFactor`），内部 16 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `F0` | Vector3 | — | Specular color when the surface is facing the camera. |
| `F90` | Vector3 | — | Specular color when the surface is tangent to the camera. |
| `Falloff` | Scalar | — | Describes the rate at which both facing and tangent colors are lerped. The curve is a power with exponent in [1/10, 10] mapped from the Falloff in [0,1]. Default to 0.722, leading to a power of 5 similar to Schlick |
| `WorldNormal` | Vector3 | — | The surface world normal. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Result` | Vector3 | The resulting specular color. |
| `LerpFactor` | Float（任意） | The linear interpolation factor used to interpolate facing and tangent colors. |

## 4. 内部构成

内部节点 16 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
