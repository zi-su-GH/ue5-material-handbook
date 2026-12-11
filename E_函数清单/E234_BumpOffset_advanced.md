# E234 · BumpOffset_advanced

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/BumpOffset_Advanced`
> 目录 `Engine_MaterialFunctions02/Utility` · 5 入 3 出 · 16 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 5 个输入（`HeightTexture`、`TextureCoordinates`、`ReferencePlane`、`HeightRatioInput`、`CameraVector`），输出 3 个（`Undeformed UVs`、`UVs`、`Distortion`），内部 16 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `HeightTexture` | Scalar | — | — |
| `TextureCoordinates` | Vector2 | — | — |
| `ReferencePlane` | Scalar | — | — |
| `HeightRatioInput` | Scalar | — | — |
| `CameraVector` | Vector3 | — | By default the camera vector in tangent space but use world space if the uv coordinates are in world space. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Undeformed UVs` | Vector2 | — |
| `UVs` | Float（任意） | — |
| `Distortion` | Float（任意） | Add uvs to the distortion before using this value as uvs. |

## 4. 内部构成

内部节点 16 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
