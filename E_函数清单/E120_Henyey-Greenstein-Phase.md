# E120 · Henyey-Greenstein-Phase

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Volumetrics/Henyey-Greenstein-Phase`
> 目录 `Engine_MaterialFunctions01/Volumetrics` · 3 入 1 出 · 22 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 3 个输入（`Anisotropy`、`AngleDegrees`、`Light Vector`），输出 1 个（`Result`），内部 22 个节点，调用了 `Pi`。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Anisotropy` | Scalar | — | 0 equals isotropic or equal scattering in all directions. 1 means full forward scattering. |
| `AngleDegrees` | Scalar | — | By default this input is not used and the angle is calculated using the input Light Vector. If this input is specified, light vector will be disregarded and the input angle will be used. In Degrees. |
| `Light Vector` | Vector3 | — | The light vector to calculate the viewing angle from. Note that if AngleDegrees is specified, this input will be ignored. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 22 个；调用了 `Pi`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
