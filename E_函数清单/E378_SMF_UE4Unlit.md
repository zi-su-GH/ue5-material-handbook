# E378 · SMF_UE4Unlit

> 路径 `/Engine/Functions/Substrate/SMF_UE4Unlit`
> 目录 `Substrate` · 2 入 1 出 · 7 个内部节点
> 菜单可见：true

## 1. 用途

Unlit material with Opacity input.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Color` | Vector3 | — | Emissive color added to the scene. |
| `Opacity` | Scalar | — | Represent the coverage of the material. 0 means 100% see through, 1 means fully opaque. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Substrate |

## 4. 内部构成

内部节点 7 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
