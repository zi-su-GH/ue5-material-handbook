# E390 · GetUserInterfaceUV

> 路径 `/Engine/Functions/UserInterface/GetUserInterfaceUV`
> 目录 `UserInterface` · 0 入 5 出 · 10 个内部节点
> 菜单可见：true

## 1. 用途

Provides access to various built in UV sets for UI materials rendered with Slate or UMG

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `9-Slice UV` | Float（任意） | The computed UVs for a 9-slice box with tiling information. If the element has no 9 slice then this just returns a tiled 0-1 uv set |
| `Pixel Size` | Float（任意） | The screen space size of the element being drawn |
| `Normalized UV` | Float（任意） | A 0-1 UV set that spans the entire element |
| `Tiling` | Float（任意） | The computed horizontal and vertical tiling for this element |
| `9-Slice UV (No Tiling)` | Float（任意） | The computed UVs for a 9-slice box without tiling information. If the element has no 9 slice then this just returns a 0-1 uv set |

## 4. 内部构成

内部节点 10 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
