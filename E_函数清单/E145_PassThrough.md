# E145 · PassThrough

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PassThrough`
> 目录 `Engine_MaterialFunctions02` · 4 入 4 出 · 8 个内部节点
> 菜单可见：true

## 1. 用途

This node simply passes any inserted values through itself. Suggested uses include, using this node to form a closer connection point for nodes on opposite sides of the graph or bufferering math operations and the nodes they connect to with this connection hub node.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `S` | Scalar | — | Insert a value to be passed through the node. |
| `V2` | Vector2 | — | Insert a value to be passed through the node. |
| `V3` | Vector3 | — | Insert a value to be passed through the node. |
| `V4` | Vector4 | — | Insert a value to be passed through the node. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `S` | Float（任意） |
| `V2` | Vector2 |
| `V3` | Vector3 |
| `V4` | Vector4 |

## 4. 内部构成

内部节点 8 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
