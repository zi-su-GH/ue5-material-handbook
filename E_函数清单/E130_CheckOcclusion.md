# E130 · CheckOcclusion

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/CheckOcclusion`
> 目录 `Engine_MaterialFunctions02` · 3 入 3 出 · 28 个内部节点
> 菜单可见：false

## 1. 用途

Checks to see if a world position is occluded by an opaque object. For use with translucent materials.

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Position To check for Occlusion` | Vector3 | — |
| `Offscreen Falloff Range` | Scalar | — |
| `Depth Occlusion Falloff` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Screen Edge And Occlusion` | Float（任意） |
| `Occlusion` | Float（任意） |
| `Screen Edge` | Float（任意） |

## 4. 内部构成

内部节点 28 个；调用了 `AddComponents`、`BreakOutFloat2Components`、`DepthFromWorldPosition`、`TransformToClipSpace`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
