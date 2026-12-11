# E096 · SkyAtmosphereImage

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/SkyAtmosphereImage`
> 目录 `Engine_MaterialFunctions01/Texturing` · 4 入 3 出 · 12 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 4 个输入（`TextureObject`、`Direction`、`Scale`、`Rotation (radian)`），输出 3 个（`Result`、`Alpha`、`Mask`），内部 12 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `TextureObject` | Texture2D | — | The texture applied on the sky sprite. |
| `Direction` | Vector3 | — | The direction in which the sky sprite needs to appear. |
| `Scale` | Vector2 | — | — |
| `Rotation (radian)` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Result` | Vector3 | UnMasked RGB image, may contain stretching, use output mask |
| `Alpha` | Float（任意） | UnMasked image alpha, may contain stretching, use output mask |
| `Mask` | Float（任意） | Mask for the area of correct projection |

## 4. 内部构成

内部节点 12 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
