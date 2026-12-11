# E111 · WorldAlignedTexture_SeperateChannels

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedTexture_SeperateChannels`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 9 出 · 60 个内部节点
> 菜单可见：true

## 1. 用途

Tiles a texture in worldspace

> 以上是引擎写在函数资产上的原文，实读。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `TextureObject` | Texture2D | — | — |
| `TextureSize (R)` | Vector3 | — | Size of texture in worldspace units |
| `TextureSize (G)` | Vector3 | — | Size of texture in worldspace units |
| `TextureSize (B)` | Vector3 | — | Size of texture in worldspace units |
| `World Space Normal` | Vector3 | — | — |
| `WorldPosition` | Vector3 | — | — |
| `ProjectionTransitionContrast` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 |
|---|
| `Z Texture (R)` |
| `XY Texture (R)` |
| `XYZ Texture (R)` |
| `Z Texture (G)` |
| `XY Texture (G)` |
| `XYZ Texture (G)` |
| `Z Texture (B)` |
| `XY Texture (B)` |
| `XYZ Texture (B)` |

## 4. 内部构成

内部节点 60 个；调用了 `CheapContrast`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
