# E109 · WorldAlignedNormal2

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedNormal2`
> 目录 `Engine_MaterialFunctions01/Texturing` · 3 入 4 出 · 56 个内部节点
> 菜单可见：false

## 1. 用途

Tiles a texture in worldspace

> 以上是引擎写在函数资产上的原文，实读。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Normal` | Vector3 | — | — |
| `TextureObject` | Texture2D | — | — |
| `TextureSize` | Vector3 | — | Size of texture in worldspace units |

## 3. 输出引脚（实读）

| 引脚 |
|---|
| `Z Texture` |
| `XY Texture` |
| `XYZ Texture` |
| `XYZFlatTop` |

## 4. 内部构成

内部节点 56 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
