# E379 · Substrate-ConductorIOR-To-F0

> 路径 `/Engine/Functions/Substrate/Substrate-ConductorIOR-To-F0`
> 目录 `Substrate` · 2 入 1 出 · 4 个内部节点
> 菜单可见：true

## 1. 用途

Convert a conductor IOR into a F0 value.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `IOR` | Vector3 | — | Index of refraction (n) |
| `Absorption` | Vector3 | — | Absorption coefficient (k). |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Vector3 |

## 4. 内部构成

内部节点 4 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
