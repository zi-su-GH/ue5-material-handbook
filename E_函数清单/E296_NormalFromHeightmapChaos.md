# E296 · NormalFromHeightmapChaos

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Procedurals/NormalFromHeightmapChaos`
> 目录 `Engine_MaterialFunctions03/Procedurals` · 3 入 1 出 · 28 个内部节点
> 菜单可见：true

## 1. 用途

EXPENSIVE - Takes a heightmap input, pans it 4 ways and generates a normal map from it.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Coordinates` | Vector2 | — | — |
| `Height Bias` | Scalar | — | Spread used to derive the height from a scalar input. Default is .005 |
| `Height` | Scalar | — | How strong the normal map will be. Default is 8. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 28 个；调用了 `Motion_4WayChaos`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
