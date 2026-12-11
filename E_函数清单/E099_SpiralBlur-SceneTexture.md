# E099 · SpiralBlur-SceneTexture

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/SpiralBlur-SceneTexture`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 2 出 · 13 个内部节点
> 菜单可见：true

## 1. 用途

Performs a Spiral Blur with controllable number of steps and offests.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Distance` | Scalar | — | Total Distance of Blur in UV Space |
| `Distance Steps` | Scalar | — | Number of steps along distance |
| `Radial Steps` | Scalar | — | Number of radial steps to perform |
| `Radial Offset` | Scalar | — | Number of radial steps to perform |
| `TempAA Radial Blur` | Scalar | — | Number of radial steps to perform |
| `TempAA Distance Blur` | Scalar | — | Number of radial steps to perform |
| `Distance Mask` | Scalar | — | Supply a mask for objects closer to the surface to receive less blur |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Result` | Vector3 | — |
| `SceneColor clamp to 0` | Float（任意） | You will need to hook this up to your opacity chain for the scenetexture to work. Since it has been clamped to 0 you should simply Add this to the rest of your opacity chain |

## 4. 内部构成

内部节点 13 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
