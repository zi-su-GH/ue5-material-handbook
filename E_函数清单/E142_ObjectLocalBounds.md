# E142 · ObjectLocalBounds

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/ObjectLocalBounds`
> 目录 `Engine_MaterialFunctions02` · 0 入 3 出 · 6 个内部节点
> 菜单可见：false

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 0 个输入，输出 3 个（`Local Bounds Minimum`、`Local Bounds Max`、`Local Bounds Size`），内部 6 个节点。它被 1 个函数调用：`BoundingBoxBased_0-1_UVW`。用途要看调用它的材质，这里不猜。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Local Bounds Minimum` | Vector3 |
| `Local Bounds Max` | Vector3 |
| `Local Bounds Size` | Float（任意） |

## 4. 内部构成

内部节点 6 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
