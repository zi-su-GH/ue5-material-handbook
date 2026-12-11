# E035 · ExponentialDensity

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Density/ExponentialDensity`
> 目录 `Engine_MaterialFunctions01/Density` · 3 入 1 出 · 15 个内部节点
> 菜单可见：true

## 1. 用途

Uses the D3DFOG_EXP function to map exponential density. The result is inverted so that 0 is returned when depth = 0 and approaches 1 as depth increases.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Depth` | Scalar | — | — |
| `Density` | Scalar | — | — |
| `Use Exp2` | Static_Bool | — | Switch to the D3DFOG_EXP2 version (more contrast) |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Unknown |

## 4. 内部构成

内部节点 15 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
