# D021 · 视差遮蔽映射 ParallaxOcclusionMapping

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ParallaxOcclusionMapping`
> 目录 `Engine_MaterialFunctions01/Texturing` · 15 入 7 出 · 127 个内部节点
> 引擎描述：视差遮蔽映射用射线步进找每个点的正确偏移。内部有循环，开销不能用指令数或着色器复杂度视图估算；要看开销，用调试自发光颜色按你设的 Min/Max 步数染色。
> 入选依据：入度 3

---

## 1. 用途

射线步进伪造真实凹凸与自阴影，127 个节点。引擎警告其开销不能用指令数估算。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Heightmap Texture` | Texture2D | — | `Custom#20`.Tex、`Custom#21`.Tex | 装高度图的贴图对象。 |
| `Height Ratio` | Scalar | — | `Multiply#19`.A、`Custom#21`.TexHeight、`Divide#46`.B 等 5 处 | 高度图相对宽度的「深度」，常用 0.05–0.1。 |
| `Min Steps` | Scalar | — | `LinearInterpolate`.B | 垂直看材质时用多少步。垂直看偏移小，步数可以少。 |
| `Max Steps` | Scalar | — | `LinearInterpolate`.A | 斜看材质时用多少步。斜看需要的步数更多。 |
| `UVs` | Vector2 | — | `Add#3`.A | 用来做映射的坐标。也可以接世界坐标的二维值。 |
| `Heightmap Channel` | Vector4 | — | `Custom#20`.HeightMapChannel、`Custom#21`.HeightMapChannel | 高度图用哪个通道。默认 Alpha。 |
| `Reference Plane` | Scalar | — | `OneMinus#1` | 视差从哪个相对点开始。1 或更大时全部向下偏，0 时全部向上偏。 |
| `Use World Coordinates` | Static_Bool | — | `StaticSwitch#1`.Value | 用世界坐标当 UV 时要跳过切线到世界的变换，省几条指令。默认关。 |
| `Specify Manual Texture Size` | Static_Bool | — | `StaticSwitch#2`.Value | 只给像素深度偏移用。手动指定贴图的世界尺寸，省掉反推尺寸的昂贵指令。默认关。 |
| `Manual Texture Size` | Scalar | — | `Multiply#3`.B | 只给像素深度偏移用。手动指定贴图的世界尺寸，省掉反推尺寸的昂贵指令。 |
| `Render Shadows (Occlusion Mapping)` | Static_Bool | — | `StaticSwitch#5`.Value、`StaticSwitch#6`.Value | 默认关阴影以省性能，用静态开关让「只做视差」的情况更便宜。遮蔽映射总会多跑一步，修正可变视步数与固定阴影步数不一致造成的瑕疵。 |
| `Light Vector` | Vector3 | — | `Multiply#56`.A | 遮蔽计算需要光源向量。建议用材质参数集，在关卡蓝图或 Actor 蓝图里设。 |
| `Shadow Steps` | Scalar | — | `Custom#21`.ShadowSteps | 阴影遮蔽这一步用多少步。 |
| `Shadow Penumbra` | Scalar | — | `Custom#21`.k | 阴影的软硬程度。单位不是度，因为换成度要多花一点指令。 |
| `Transform To VertexNormal` | Static_Bool | — | `StaticSwitch#3`.Value | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Parallax UVs` | Unknown | `FeatureLevelSwitch#0` | 输入 UV 加上视差偏移后的结果。 |
| `Offset Only` | Unknown | `FeatureLevelSwitch#1` | 只有视差产生的偏移量。 |
| `Shadow` | Unknown | `FeatureLevelSwitch#5` | 按指定光源向量算出的阴影，颜色是黑的。要着色就先加颜色并 clamp 到 1，再乘到底色上。等像素深度偏移能在主动态阴影流程里用，这个做法就过时了。 |
| `Pixel Depth Offset` | Unknown | `FeatureLevelSwitch#4` | 像素深度偏移用来和其他网格以及它们投的阴影精确相交。但会和动态阴影冲突：原始深度会把偏移后的新深度遮住。 |
| `World Position` | Float（任意） | `Subtract` | 算上偏移后的世界坐标。可以做虚拟世界坐标贴图：把这个 Z 当顶点法线减掉（地面用 0,0,1）。 |
| `Tangent Light Vector` | Float（任意） | `Transform#18` | 转到切线空间的光源向量。做自定义光照效果用。 |
| `Material Complexity - Steps Debug` | Vector3 | `Custom#5` | 像素深度偏移用来和其他网格以及它们投的阴影精确相交。但会和动态阴影冲突：原始深度会把偏移后的新深度遮住。 |

## 4. 内部结构

共 127 个节点：`FunctionInput` ×17、`Multiply` ×12、`Divide` ×10、`ComponentMask` ×8、`Constant` ×8、`FunctionOutput` ×7、`MaterialFunctionCall` ×6、`StaticSwitch` ×5、`CameraVectorWS` ×4、`Abs` ×4、`FeatureLevelSwitch` ×4、`QualitySwitch` ×4、`StaticBool` ×4、`Custom` ×3、`DDX` ×3、`DDY` ×3、`DotProduct` ×2、`VertexNormalWS` ×2、`Transform` ×2、`Floor` ×2、`WorldPosition` ×2、`Add` ×2、`AppendVector` ×2、`OneMinus` ×2、`TextureCoordinate` ×1、`LinearInterpolate` ×1、`TextureObject` ×1、`Max` ×1、`Distance` ×1、`Normalize` ×1、`ScalarParameter` ×1、`Subtract` ×1、`Clamp` ×1。

关键参数：`Constant` = 0 ×5；`Constant` = 1 ×3；参数 `Max Expensive Steps Debug Color`。

内部调用：`CameraDirectionVector`、`TransformToZVector`、`VectorLength`。

连线 165 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
