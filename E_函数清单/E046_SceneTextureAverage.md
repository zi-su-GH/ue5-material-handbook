# E046 · SceneTextureAverage

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/SceneTextureAverage`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 1 入 1 出 · 19 个内部节点
> 菜单可见：true

## 1. 用途

Samples and averages the scene texture 8 times in a circular pattern.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `OffsetAmount` | Vector2 | — | Scene color offset fraction. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `8 Samples` | Float（任意） |

## 4. 内部构成

内部节点 19 个；调用了 `BlurSampleOffsets`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
