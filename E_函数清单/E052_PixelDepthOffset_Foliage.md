# E052 · PixelDepthOffset_Foliage

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Lighting/PixelDepthOffset_Foliage`
> 目录 `Engine_MaterialFunctions01/Lighting` · 6 入 3 出 · 28 个内部节点
> 菜单可见：true

## 1. 用途

This function helps set up PixelDepthOffset for foliage meshes.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `WorldPositionOffset` | Vector3 | — | WorldPositionOffset before PixelDepth modifications |
| `Dynamic Shadow Distance` | Scalar | — | This will mask the PixelDepthOffset by the dynamic shadow distance. This is necessary when using for lighting since PDO only works with Distance Field shadows currently. If 0 it is disabled. |
| `Dynamic Shadow Fade Length` | Scalar | — | This is how long the fade length for the dynamic shadow mask is. Defaults to 10% of Shadow Distance input. |
| `Initial Radius` | Scalar | — | This is the radius of the mesh this will be used on, without any scaling. This is required since foliage does not have access to the objectradius or bounds. |
| `CustomUV Input` | Vector2 | — | This needs to be the same UV channel as the one connected to the CustomUV output of this function. |
| `Depth Texture` | Scalar | — | This should be a linear depth texture. It should be in the 0-1 range with values closest to the camera being black and values further from the camera being white. This is inverse of typical depth/heightmaps but makes this function cheaper. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `World Position Offset` | Float（任意） | Pulle the object fowards the camera by object Radius. Connect this to WorldPositionOffset in the material. |
| `Custom UVs` | Float（任意） | This output needs to be hooked up to one of the material's unused CustomUV input pins. Then the matching TextureCoordinate node needs to be input on the INPUT side of this function node. |
| `Pixel Depth Offset` | Float（任意） | — |

## 4. 内部构成

内部节点 28 个；调用了 `CameraDepthFade`、`FoliageScaleFactor`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
