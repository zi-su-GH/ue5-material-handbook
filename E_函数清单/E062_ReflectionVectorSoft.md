# E062 · ReflectionVectorSoft

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Reflections/ReflectionVectorSoft`
> 目录 `Engine_MaterialFunctions01/Reflections` · 2 入 1 出 · 6 个内部节点
> 菜单可见：false

## 1. 用途

Softens the normal for a smoother reflection

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Normal` | Vector3 | — | Normal used for the reflection to be softened |
| `Softness` | Scalar | — | value from 0 to 1 |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 6 个；调用了 `CustomReflectionVector`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
