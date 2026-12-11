# E029 · DebugIntValues

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Debug/DebugIntValues`
> 目录 `Engine_MaterialFunctions01/Debug` · 4 入 1 出 · 65 个内部节点
> 菜单可见：false

## 1. 用途

Enter a value into the material function and read its return value as a number in uv space.

> 以上是引擎写在函数资产上的原文，实读。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Number` | Scalar | — | — |
| `MaximumNumberOfDigits` | Scalar | — | Max number of displayed integers. |
| `DebugTextLocation RG_UpperRight BA_LowerLeft` | Vector4 | — | — |
| `UVs` | Vector2 | — | — |

## 3. 输出引脚（实读）

| 引脚 |
|---|
| `Result` |

## 4. 内部构成

内部节点 65 个；调用了 `TextureCropping`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文*
