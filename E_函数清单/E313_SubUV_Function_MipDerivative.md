# E313 · SubUV_Function_MipDerivative

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Texturing/SubUV_Function_MipDerivative`
> 目录 `Engine_MaterialFunctions03/Texturing` · 4 入 3 出 · 37 个内部节点
> 菜单可见：true

## 1. 用途

Allows SubUV blending of multiple texture frames in a single texture. This MipDerivative version is used to fix mipmap artifacts coming from tiling textures.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Texture` | Texture2D | — |
| `UVs` | Vector2 | — |
| `SubImages` | Vector2 | — |
| `Frame` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `RGB` | Float（任意） |
| `Alpha` | Float（任意） |
| `UVs` | Float（任意） |

## 4. 内部构成

内部节点 37 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
