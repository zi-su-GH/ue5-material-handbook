# E191 · UnpackNormalFromFloat

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Normals/UnpackNormalFromFloat`
> 目录 `Engine_MaterialFunctions02/Normals` · 1 入 4 出 · 78 个内部节点
> 菜单可见：true

## 1. 用途

Unpack Normal/Float3 values from a scalar value

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Scalar Value` | Scalar | — | To be used with processed normal maps. Example packed and unpacked values stored within the function. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `( z sign ) XXYY.0` | Float（任意） |
| `XXY.YZZ Normalized Vector` | Float（任意） |
| `XXY.YZZ Vector` | Float（任意） |
| `( z sign ) XXX.YYY Normal` | Float（任意） |

## 4. 内部构成

内部节点 78 个；调用了 `DebugFloat3Values`、`DebugFloat4Values`、`MakeFloat3`、`PassThrough`、`SafeNormalize`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
