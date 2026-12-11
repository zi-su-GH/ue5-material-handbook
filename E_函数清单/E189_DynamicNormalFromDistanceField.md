# E189 · DynamicNormalFromDistanceField

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Normals/DynamicNormalFromDistanceField`
> 目录 `Engine_MaterialFunctions02/Normals` · 6 入 4 出 · 40 个内部节点
> 菜单可见：true

## 1. 用途

Generate animated normals from offset distance fields using this material function. A normal lip will form as the distance field errodes away using a user specified alpha value. Note: multiple distance fields can dynamically be combined together using a "min" operation to generate fluid results. If you wish to invert the results invert the distance field before feeding it into the function.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Right Shifted Distance Field` | Scalar | — | Create a texture that is a distance field, offset the red channel x units to the right and the green channel x units upward. |
| `Downward Shifted Distance Field` | Scalar | — | Create a texture that is a distance field, offset the red channel x units to the right and the green channel x units upward. |
| `Unshifted distance field` | Scalar | — | Create a texture that is a distance field, offset the red channel x units to the right and the green channel x units upward. |
| `Normal Lip Curvature` | Scalar | — | — |
| `Normal Lip Tightness` | Scalar | — | — |
| `Dissolve Alpha` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Normal` | Float（任意） | — |
| `Mask` | Float（任意） | — |
| `Normal XY (Advanced)` | Float（任意） | This output can be added with similar outputs before Derive Normal Z is run on the composited value. This is exposed to save instructions in that scenario. |
| `Thresholded Gradients (Advanced)` | Float（任意） | This output can be used to generate custom normals or other operations. The blue channel can be used to represent a psuedo thickness value. |

## 4. 内部构成

内部节点 40 个；调用了 `BreakOutFloat3Components`、`CheapContrast`、`HeightLerp`、`LinearGradient`、`MakeFloat3`、`TimeWithSpeedVariable`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
