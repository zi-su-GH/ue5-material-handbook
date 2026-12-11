# E112 · ZWorldSpaceFlow

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ZWorldSpaceFlow`
> 目录 `Engine_MaterialFunctions01/Texturing` · 6 入 1 出 · 45 个内部节点
> 菜单可见：true

## 1. 用途

Pushing the FlowTexture along the direction of the FlowDirection

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `FlowSpeed` | Scalar | — | — |
| `FlowTexture` | Texture2D | — | — |
| `FlowStrength` | Scalar | — | — |
| `FlowDirection` | Vector2 | — | Flow Direction in Tangent Space from -1 to 1 |
| `TextureSize` | Vector3 | — | 贴图在世界空间里的尺寸（厘米）。 |
| `WorldPosition` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 45 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
