# E109 · WorldAlignedNormal2

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedNormal2`
> 目录 `Engine_MaterialFunctions01/Texturing` · 3 入 4 出 · 56 个内部节点
> 菜单可见：false

## 1. 用途

在世界空间平铺贴图。

> 引擎写在函数资产上的说明，实读；中文是译的。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Normal` | Vector3 | — | — |
| `TextureObject` | Texture2D | — | — |
| `TextureSize` | Vector3 | — | 贴图在世界空间里的尺寸（厘米）。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Z Texture` | Float（任意） |
| `XY Texture` | Float（任意） |
| `XYZ Texture` | Float（任意） |
| `XYZFlatTop` | Float（任意） |

## 4. 内部构成

内部节点 56 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（中译）*
