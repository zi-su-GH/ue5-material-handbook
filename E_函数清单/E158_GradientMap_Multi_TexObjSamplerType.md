# E158 · GradientMap_Multi_TexObjSamplerType

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Gradients/GradientMap_Multi_TexObjSamplerType`
> 目录 `Engine_MaterialFunctions02/Gradients` · 4 入 2 出 · 17 个内部节点
> 菜单可见：true

## 1. 用途

Maps a 0-1 value to a color gradient slice. See the default textures for example content. (This material function differs from GradientMap_Multi by using the texture's sampler type rather than utilizing shared:wrap)

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Number Of Gradients In the Gradient Map` | Scalar | — | — |
| `Greyscale Value To Gradient Map` | Scalar | — | — |
| `Index (0 Based)` | Scalar | — | The first index is 0 and the last index is (number of gradients in the gradient map) -1. |
| `Gradient Texture` | Texture2D | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `RGB` | Vector3 |
| `A` | Float（任意） |

## 4. 内部构成

内部节点 17 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
