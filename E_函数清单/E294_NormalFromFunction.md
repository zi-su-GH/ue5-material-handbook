# E294 · NormalFromFunction

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Procedurals/NormalFromFunction`
> 目录 `Engine_MaterialFunctions03/Procedurals` · 6 入 4 出 · 28 个内部节点
> 菜单可见：true

## 1. 用途

Takes a heightmap input and generates a normal map from it.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Coordinates` | Vector2 | — | — |
| `Height Map UV Offset` | Scalar | — | Spread used to derive the height from a scalar input. Default is .005 |
| `Normal Map Intensity` | Scalar | — | How strong the normal map will be. Default is 8. |
| `Function(UV1)` | Vector3 | — | — |
| `Function(UV2)` | Vector3 | — | — |
| `Function(UV3)` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Normal` | Float（任意） |
| `UV1` | Vector2 |
| `UV2` | Float（任意） |
| `UV3` | Float（任意） |

## 4. 内部构成

内部节点 28 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
