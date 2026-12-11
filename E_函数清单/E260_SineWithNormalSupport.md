# E260 · SineWithNormalSupport

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/SineWithNormalSupport`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 5 入 2 出 · 32 个内部节点
> 菜单可见：false

## 1. 用途

Very specific material function that projects into world space and then maps a normal map in that direction and bends its normals to face in the new direction.  For test purposes only. (May remove eventually)  Outputs worls space normals

> 引擎写在函数资产上的原文，尚未翻译。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 |
|---|---|---|
| `X world dot` | Scalar | — |
| `Rotation fudge factor` | Scalar | — |
| `Y world dot` | Scalar | — |
| `World Position` | Vector3 | — |
| `time` | Scalar | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Sine Wave World Normal` | Float（任意） |
| `SineWave` | Float（任意） |

## 4. 内部构成

内部节点 32 个；调用了 `TimeWithSpeedVariable`、`VectorToRadialValue`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
