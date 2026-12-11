# E295 · NormalFromHeightmap

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Procedurals/NormalFromHeightmap`
> 目录 `Engine_MaterialFunctions03/Procedurals` · 5 入 1 出 · 33 个内部节点
> 菜单可见：true

## 1. 用途

Takes a heightmap input and generates a normal map from it.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Height Map` | Texture2D | — | Uses the R channel as the heightmap by default. |
| `Normal Map Intensity` | Scalar | — | How strong the normal map will be. Default is 8. |
| `Height Map UV Offset` | Scalar | — | Spread used to derive the height from a scalar input. Default is .005 |
| `Coordinates` | Vector2 | — | — |
| `Height Map Channel Selector` | Vector4 | — | If you would like the red channel to be used to generate the normal map enter (1,0,0,0). If the green channel is preferred enter (0,1,0,0) etc. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 33 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
