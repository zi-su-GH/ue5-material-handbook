# E377 · SMF_UE4Legacy

> 路径 `/Engine/Functions/Substrate/SMF_UE4Legacy`
> 目录 `Substrate` · 7 入 1 出 · 14 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 7 个输入（`Base Color`、`Metallic`、`Specular`、`Roughness`、`Normal`、`Emissive Color` 等），输出 1 个（`Result`），内部 14 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Base Color` | Vector3 | — | Defines the overall color of the Material. |
| `Metallic` | Scalar | — | Controls how "metal-like" your surface looks like. 0 means dielectric, 1 means conductor. |
| `Specular` | Scalar | — | Used to scale the current amount of specularity on non-metallic surfaces and is a value between 0 and 1. |
| `Roughness` | Scalar | — | Controls how rough the Material is. Roughness of 0 (smooth) is a mirror reflection and 1 (rough) is completely matte or diffuse. |
| `Normal` | Vector3 | — | The surface normal. (default value assumes normal is specified in tangent space) |
| `Emissive Color` | Vector3 | — | Emissive Color. |
| `Opacity` | Scalar | — | Opacity can be used to alpha fade out a surface when using any of the translucent blending modes. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Substrate |

## 4. 内部构成

内部节点 14 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
