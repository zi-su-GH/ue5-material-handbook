# E093 · Parallax_For_Bomb

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/Parallax_For_Bomb`
> 目录 `Engine_MaterialFunctions01/Texturing` · 14 入 7 出 · 121 个内部节点
> 菜单可见：false

## 1. 用途

视差遮蔽映射用射线步进找每个点的正确偏移。内部有循环，开销不能用指令数或着色器复杂度视图估算；要看开销，用调试自发光颜色按你设的 Min/Max 步数染色。

> 引擎写在函数资产上的说明，实读；中文是译的。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Heightmap Texture` | Texture2D | — | 装高度图的贴图对象。 |
| `Height Ratio` | Scalar | — | 高度图相对宽度的「深度」，常用 0.05–0.1。 |
| `Min Steps` | Scalar | — | 垂直看材质时用多少步。垂直看偏移小，步数可以少。 |
| `Max Steps` | Scalar | — | 斜看材质时用多少步。斜看需要的步数更多。 |
| `UVs` | Vector2 | — | 用来做映射的坐标。也可以接世界坐标的二维值。 |
| `Heightmap Channel` | Vector4 | — | 高度图用哪个通道。默认 Alpha。 |
| `Reference Plane` | Scalar | — | 视差从哪个相对点开始。1 或更大时全部向下偏，0 时全部向上偏。 |
| `Specify Manual Texture Size` | Static_Bool | — | 只给像素深度偏移用。手动指定贴图的世界尺寸，省掉反推尺寸的昂贵指令。默认关。 |
| `Manual Texture Size` | Scalar | — | 只给像素深度偏移用。手动指定贴图的世界尺寸，省掉反推尺寸的昂贵指令。 |
| `Override Camera Vector` | Vector3 | — | When this pin is used, the "Use World Coordinates" option will be bypassed. This allows you to perform your own transform into an arbitrary basis for the inital camera trace. This was added mostly to add support for triplanar mapping and texture bombing. |
| `Render Shadows (Occlusion Mapping)` | Static_Bool | — | 默认关阴影以省性能，用静态开关让「只做视差」的情况更便宜。遮蔽映射总会多跑一步，修正可变视步数与固定阴影步数不一致造成的瑕疵。 |
| `Light Vector` | Vector3 | — | 遮蔽计算需要光源向量。建议用材质参数集，在关卡蓝图或 Actor 蓝图里设。 |
| `Shadow Steps` | Scalar | — | 阴影遮蔽这一步用多少步。 |
| `Shadow Penumbra` | Scalar | — | 阴影的软硬程度。单位不是度，因为换成度要多花一点指令。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Parallax UVs` | Float（任意） | 输入 UV 加上视差偏移后的结果。 |
| `Offset Only` | Unknown | 只有视差产生的偏移量。 |
| `Shadow` | Unknown | 按指定光源向量算出的阴影，颜色是黑的。要着色就先加颜色并 clamp 到 1，再乘到底色上。等像素深度偏移能在主动态阴影流程里用，这个做法就过时了。 |
| `Pixel Depth Offset` | Unknown | 像素深度偏移用来和其他网格以及它们投的阴影精确相交。但会和动态阴影冲突：原始深度会把偏移后的新深度遮住。 |
| `World Position` | Float（任意） | 算上偏移后的世界坐标。可以做虚拟世界坐标贴图：把这个 Z 当顶点法线减掉（地面用 0,0,1）。 |
| `Tangent Light Vector` | Float（任意） | 转到切线空间的光源向量。做自定义光照效果用。 |
| `Material Complexity - Steps Debug` | Vector3 | 像素深度偏移用来和其他网格以及它们投的阴影精确相交。但会和动态阴影冲突：原始深度会把偏移后的新深度遮住。 |

## 4. 内部构成

内部节点 121 个；调用了 `CameraDirectionVector`、`ParallaxOcclusionMapping`、`VectorLength`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（中译）*
