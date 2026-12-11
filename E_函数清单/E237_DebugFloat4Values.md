# E237 · DebugFloat4Values

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/DebugFloat4Values`
> 目录 `Engine_MaterialFunctions02/Utility` · 5 入 2 出 · 31 个内部节点
> 菜单可见：true

## 1. 用途

接一个向量进来，预览输出就能看到它的数值。

> 引擎写在函数资产上的说明，实读；中文是译的。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Vector4` | Vector4 | — | Enter a number to view. |
| `MaximumNumberOfDigits` | Scalar | — | 小数点两边各显示几位。 |
| `UVs` | Vector2 | — | — |
| `DebugTextLocation RG_UpperRight BA_LowerLeft` | Vector4 | — | — |
| `Component Spacing` | Vector4 | — | RG 在右上，BA 在左下。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `ColorCodedOutput` | Float（任意） |
| `GreyScaleOutput` | Float（任意） |

## 4. 内部构成

内部节点 31 个；调用了 `BreakOutFloat4Components`、`DebugScalarValues`、`TextureCropping`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（中译）*
