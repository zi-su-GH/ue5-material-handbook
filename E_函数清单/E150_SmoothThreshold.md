# E150 · SmoothThreshold

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/SmoothThreshold`
> 目录 `Engine_MaterialFunctions02` · 3 入 1 出 · 15 个内部节点
> 菜单可见：true

## 1. 用途

Smooth contrast applied after a threshold value is passed

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Gradient` | Scalar | — | Input a value to use as the base for the contrast operation. |
| `Cutoff Value` | Scalar | — | Values from the gradient input below this value will be effected by the operation. |
| `Lerp Value` | Scalar | — | Add a negative or positive number to smoothly ramp to from the original values. Ramping occurs in values lower than the Cutoff Value. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Result` | Unknown | Be sure to clamp the values if needed. There is no cap on the outputed range. |

## 4. 内部构成

内部节点 15 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
