# E111 · WorldAlignedTexture_SeperateChannels

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedTexture_SeperateChannels`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 9 出 · 60 个内部节点
> 菜单可见：true

## 1. 用途

在世界空间平铺贴图。

> 引擎写在函数资产上的说明，实读；中文是译的。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `TextureObject` | Texture2D | — | — |
| `TextureSize (R)` | Vector3 | — | 贴图在世界空间里的尺寸（厘米）。 |
| `TextureSize (G)` | Vector3 | — | 贴图在世界空间里的尺寸（厘米）。 |
| `TextureSize (B)` | Vector3 | — | 贴图在世界空间里的尺寸（厘米）。 |
| `World Space Normal` | Vector3 | — | — |
| `WorldPosition` | Vector3 | — | — |
| `ProjectionTransitionContrast` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Z Texture (R)` | Float（任意） |
| `XY Texture (R)` | Float（任意） |
| `XYZ Texture (R)` | Float（任意） |
| `Z Texture (G)` | Float（任意） |
| `XY Texture (G)` | Float（任意） |
| `XYZ Texture (G)` | Float（任意） |
| `Z Texture (B)` | Float（任意） |
| `XY Texture (B)` | Float（任意） |
| `XYZ Texture (B)` | Float（任意） |

## 4. 内部构成

内部节点 60 个；调用了 `CheapContrast`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（中译）*
