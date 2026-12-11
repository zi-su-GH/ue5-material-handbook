# E241 · DynamicBranch

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/DynamicBranch`
> 目录 `Engine_MaterialFunctions02/Utility` · 3 入 1 出 · 6 个内部节点
> 菜单可见：true

## 1. 用途

The code connected to the "Color Input 1" will be executed if the alpha is greater than 0 and the "Color Input 0" input code will be evaluated  if the alpha is 0. Dynamic branches are best used when masking 20 or more instructions or a texture sample.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `Alpha` | Scalar | — |
| `Color Input 0` | Vector3 | — |
| `Color Input 1` | Vector3 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Unknown |

## 4. 内部构成

内部节点 6 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
