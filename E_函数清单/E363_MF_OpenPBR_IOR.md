# E363 · MF_OpenPBR_IOR

> 路径 `/Engine/Functions/Substrate/MF_OpenPBR_IOR`
> 目录 `Substrate` · 6 入 2 出 · 42 个内部节点
> 菜单可见：false

## 1. 用途

Modulate F0 factor according to OpenPBR spec (https://academysoftwarefoundation.github.io/OpenPBR/#mjx-eqn-effective_coat_ior)

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `specular_ior` | Scalar | — |
| `specular_weight` | Scalar | — |
| `coat_ior` | Scalar | — |
| `coat_weight` | Scalar | — |
| `thin_film_ior` | Scalar | — |
| `thin_film_weight` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `IOR` | Float（任意） |
| `F0` | Float（任意） |

## 4. 内部构成

内部节点 42 个；调用了 `Substrate-IOR-To-F0`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
