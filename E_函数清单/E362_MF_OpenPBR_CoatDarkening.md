# E362 · MF_OpenPBR_CoatDarkening

> 路径 `/Engine/Functions/Substrate/MF_OpenPBR_CoatDarkening`
> 目录 `Substrate` · 4 入 1 出 · 18 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 4 个输入（`CoatIOR`、`Darkening`、`BaseAlbedo`、`BaseRoughness`），输出 1 个（`Result`），内部 18 个节点，调用了 `MF_AverageAlbedo`、`MF_SchlickApprox`。它被 2 个函数调用：`MF_Substrate_OpenPBR_Opaque`、`MF_Substrate_OpenPBR_Translucent`。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `CoatIOR` | Scalar | — |
| `Darkening` | Vector3 | — |
| `BaseAlbedo` | Vector3 | — |
| `BaseRoughness` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 18 个；调用了 `MF_AverageAlbedo`、`MF_SchlickApprox`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
