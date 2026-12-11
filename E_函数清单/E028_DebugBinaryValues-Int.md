# E028 · DebugBinaryValues-Int

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Debug/DebugBinaryValues-Int`
> 目录 `Engine_MaterialFunctions01/Debug` · 3 入 1 出 · 60 个内部节点
> 菜单可见：true

## 1. 用途

Displays the bit pattern of the input value as a floating point number.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Number To Convert` | Scalar | — | Since this is the (int) version, the input will be cast to an int which means the fraction will be truncated. |
| `Number of Bits` | Scalar | — | The default is 32-bit since all HLSL float and int operations are 32-bit. It may be desirable to view only 8 or 16-bits when debugging custom bit packing functions. Note that this bit setting is display only, it does not affect how any calculations are done. |
| `UVs` | Vector2 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Result` | Float（任意） |

## 4. 内部构成

内部节点 60 个；调用了 `AlphaOffset`、`BreakOutFloat2Components`、`DebugIntValues`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
