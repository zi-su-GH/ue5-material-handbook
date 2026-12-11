# E091 · PackedDistanceField

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/PackedDistanceField`
> 目录 `Engine_MaterialFunctions01/Texturing` · 5 入 1 出 · 10 个内部节点
> 菜单可见：true

## 1. 用途

Reads Distance Field textures packed as a subUV

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `PackedDistanceField` | Texture2D | — | DistanceField Texture packed as SubUV |
| `UVs` | Vector2 | — | — |
| `ImageCount` | Vector2 | — | How many images horizontally and vertically |
| `ImageNumber` | Scalar | — | Which image to grab, left to right top to bottom |
| `EdgeSoftness` | Scalar | — | How soft the distance field edge should be |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 10 个；调用了 `DistanceField`、`SubUV_Function`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
