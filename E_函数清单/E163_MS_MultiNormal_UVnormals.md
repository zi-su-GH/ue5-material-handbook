# E163 · MS_MultiNormal_UVnormals

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/MAXScripts/MS_MultiNormal_UVnormals`
> 目录 `Engine_MaterialFunctions02/MAXScripts` · 0 入 3 出 · 23 个内部节点
> 菜单可见：true

## 1. 用途

This material function was designed to be used in conjunction with the MAXScript located here "\UE4\Engine\Extras\3dsMaxScripts\MultiNormal.ms". This particular function outputs vertex normals stored in the UVs.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Tangent Space UVs` | Float（任意） |
| `Custom UV 4` | Float（任意） |
| `Custom UV 5` | Float（任意） |

## 4. 内部构成

内部节点 23 个；调用了 `BreakOutFloat2Components`、`BreakOutFloat3Components`、`MakeFloat3`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
