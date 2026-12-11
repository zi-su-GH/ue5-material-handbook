# E177 · DeriveNormalZ_Function

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/DeriveNormalZ_Function`
> 目录 `Engine_MaterialFunctions02/Math` · 3 入 1 出 · 12 个内部节点
> 菜单可见：true

## 1. 用途

DeriveNormalZ expanded into a material function, including helpful features like safe normalization and a z sign input.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `XY vector` | Vector2 | — | — |
| `Z sign` | Scalar | — | Defaults to 1.0. Alternatively enter -1.0. |
| `Default Normalization vector` | Vector3 | — | If the function fails this value will be used instead. It could fail if the vectors length is 0. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 12 个；调用了 `SafeNormalize`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
