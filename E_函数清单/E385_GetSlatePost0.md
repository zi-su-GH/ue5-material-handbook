# E385 · GetSlatePost0

> 路径 `/Engine/Functions/UserInterface/GetSlatePost0`
> 目录 `UserInterface` · 1 入 4 出 · 13 个内部节点
> 菜单可见：true

## 1. 用途

Reference to slate postprocessed copy 0 of backbuffer. Copy only occurs if widget using material is present. Space is freed when not in use.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `UVs (Optional)` | Vector2 | — | UV to read slate post buffer with, suggest using 'ScreenPosition' as base for any manipulation. Default is 'ScreenPosition' |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `RGB` | Vector3 |
| `LinearRGB` | Float（任意） |
| `RGBA` | Vector4 |
| `LinearRGBA` | Float（任意） |

## 4. 内部构成

内部节点 13 个；调用了 `MakeFloat3`、`MakeFloat4`、`sRGBToLinear`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
