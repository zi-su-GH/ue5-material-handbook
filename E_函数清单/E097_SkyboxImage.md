# E097 · SkyboxImage

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/SkyboxImage`
> 目录 `Engine_MaterialFunctions01/Texturing` · 4 入 3 出 · 36 个内部节点
> 菜单可见：true

## 1. 用途

Projects an image onto an infinite sphere, useful for putting images in the skybox

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `TextureObject` | Texture2D | — |
| `ImageVector` | Vector3 | — |
| `Scale` | Vector2 | — |
| `Rotation 0-1` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `RGB` | Vector3 | UnMasked RGB image, may contain stretching, use output mask |
| `Alpha` | Float（任意） | UnMasked image alpha, may contain stretching, use output mask |
| `Mask` | Float（任意） | Mask for the area of correct projection |

## 4. 内部构成

内部节点 36 个；调用了 `BreakOutFloat2Components`、`RotateVector`、`ScaleUVsByCenter`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
