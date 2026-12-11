# E034 · ApplyDBuffer

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Decal/ApplyDBuffer`
> 目录 `Engine_MaterialFunctions01/Decal` · 4 入 1 出 · 27 个内部节点
> 菜单可见：true

## 1. 用途

Apply DBuffer directly to material attributes. This replicates the logic automatically applied by the Dbuffer Decal Response material setting. Material normal should be in world space.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `InMaterial` | Material_Attributes | — |
| `DBufferA` | Vector4 | — |
| `DBufferB` | Vector4 | — |
| `DBufferC` | Vector4 | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `OutMaterial` | MaterialAttributes |

## 4. 内部构成

内部节点 27 个；调用了 `BreakOutFloat4Components`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
