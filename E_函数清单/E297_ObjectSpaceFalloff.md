# E297 · ObjectSpaceFalloff

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Procedurals/ObjectSpaceFalloff`
> 目录 `Engine_MaterialFunctions03/Procedurals` · 10 入 1 出 · 44 个内部节点
> 菜单可见：true

## 1. 用途

Derives a falloff based on object's location.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Falloff Hardness` | Scalar | — | 0 - 100 defines sharpness of falloff. |
| `Aspect Ratio - V` | Scalar | — | Bias V shape of results. |
| `Aspect Ratio - U` | Scalar | — | Bias U shape of results. |
| `Invert 2nd channel` | Static_Bool | — | Swap between using B and G for 2nd coordinate for spheremask. |
| `Falloff Scale` | Scalar | — | — |
| `Offset - V` | Scalar | — | — |
| `Offset - U` | Scalar | — | — |
| `Invert 1st Channel` | Static_Bool | — | Swap between using R and G for 2nd coordinate for spheremask. |
| `Projection Transform Switch` | Static_Bool | — | If true, ignores object's local transform when generating results. |
| `Offset Transform Switch` | Static_Bool | — | If true, ignores object's local transform when applying offsets. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 44 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
