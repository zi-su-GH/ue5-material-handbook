# E289 · CurlFrom3DDeriv

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Procedurals/CurlFrom3DDeriv`
> 目录 `Engine_MaterialFunctions03/Procedurals` · 3 入 1 出 · 11 个内部节点
> 菜单可见：true

## 1. 用途

Compute curl of at 3D vector field from result of Prepare3DDeriv/Compute3DDeriv

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `dx` | Vector3 | — | Derivative in X direction |
| `dy` | Vector3 | — | Derivative in Y direction |
| `dz` | Vector3 | — | Derivative in Z direction |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Curl` | Float（任意） | Curl of vector field from 3D derivatives |

## 4. 内部构成

内部节点 11 个；调用了 `BreakOutFloat3Components`、`MakeFloat3`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
