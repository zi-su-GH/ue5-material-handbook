# E375 · SMF_Coated

> 路径 `/Engine/Functions/Substrate/SMF_Coated`
> 目录 `Substrate` · 13 入 1 出 · 28 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 13 个输入（`Coat Specular`、`Coat Roughness`、`Coat Normal`、`Coat Color`、`Coat Emissive Color`、`Thickness factor` 等），输出 1 个（`Result`），内部 28 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Coat Specular` | Scalar | — | — |
| `Coat Roughness` | Scalar | — | — |
| `Coat Normal` | Vector3 | — | — |
| `Coat Color` | Vector3 | — | Transmittance color for a direction perpendicular to the surface. |
| `Coat Emissive Color` | Vector3 | — | — |
| `Thickness factor` | Scalar | — | — |
| `Base Color` | Vector3 | — | — |
| `Metallic` | Scalar | — | — |
| `Specular` | Scalar | — | — |
| `Roughness` | Scalar | — | — |
| `Normal` | Vector3 | — | — |
| `Emissive Color` | Vector3 | — | — |
| `Opacity` | Scalar | — | Opacity can be used to alpha fade out a surface when using any of the translucent blending modes. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Substrate |

## 4. 内部构成

内部节点 28 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
