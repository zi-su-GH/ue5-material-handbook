# E090 · MotionBlur-Texture

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/MotionBlur-Texture`
> 目录 `Engine_MaterialFunctions01/Texturing` · 5 入 2 出 · 10 个内部节点
> 菜单可见：true

## 1. 用途

Blurs a Texture along a specified 2D Axis

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `TextureObject` | Texture2D | — | Supply the Texture to Blur as a TextureObject node |
| `UV` | Vector2 | — | UVs for blurring |
| `Vector` | Vector2 | — | V2 vector for blur direction |
| `Distance` | Scalar | — | Total Distance of Blur in UV Space |
| `Steps` | Scalar | — | Number of steps |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Result` | Vector3 | — |
| `Results with Chromatic Shift` | Vector3 | Blurs a texture along a given axis with a chromatic shift operation applied. |

## 4. 内部构成

内部节点 10 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
