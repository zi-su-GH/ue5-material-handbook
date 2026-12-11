# E110 · WorldAlignedTexture_MipBias

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedTexture_MipBias`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 3 出 · 39 个内部节点
> 菜单可见：true

## 1. 用途

在世界空间平铺贴图。

> 引擎写在函数资产上的说明，实读；中文是译的。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `World Space Normal` | Vector3 | — | — |
| `TextureObject` | Texture2D | — | — |
| `TextureSize` | Vector3 | — | 贴图在世界空间里的尺寸（厘米）。 |
| `WorldPosition` | Vector3 | — | — |
| `Export Float 4` | Static_Bool | — | 默认关。 |
| `ProjectionTransitionContrast` | Scalar | — | — |
| `MipBias` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `XYZ Texture` | Float（任意） |
| `XY Texture` | Float（任意） |
| `Z Texture` | Unknown |

## 4. 内部构成

内部节点 39 个；调用了 `CheapContrast`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（中译）*
