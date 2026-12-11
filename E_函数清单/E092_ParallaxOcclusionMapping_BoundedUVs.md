# E092 · ParallaxOcclusionMapping_BoundedUVs

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ParallaxOcclusionMapping_BoundedUVs`
> 目录 `Engine_MaterialFunctions01/Texturing` · 13 入 6 出 · 147 个内部节点
> 菜单可见：true

## 1. 用途

Parallax Occlusion Mapping uses Ray Tracing to find the correct offsets at each point. Keep in mind that the material cost will not be easily trackable using the instruction count or shader complexity view due to the nature of the loops involved. Use the debug emissive colors to get an idea of expense based on your specified Min and Max Step sizes. This version allows inputting a Bounded UV range and will ignore samples outside and provide a mask for when the trace leaves the bounded region.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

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
| `Use World Coordinates` | Static_Bool | — | 用世界坐标当 UV 时要跳过切线到世界的变换，省几条指令。默认关。 |
| `Specify Manual Texture Size` | Static_Bool | — | 只给像素深度偏移用。手动指定贴图的世界尺寸，省掉反推尺寸的昂贵指令。默认关。 |
| `Manual Texture Size` | Scalar | — | 只给像素深度偏移用。手动指定贴图的世界尺寸，省掉反推尺寸的昂贵指令。 |
| `ClampMinMax` | Vector4 | — | 高度图用哪个通道。默认 Alpha。 |
| `Ray Direction` | Vector3 | — | 占位输入，不起作用。 |
| `Transform To VertexNormal` | Static_Bool | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Parallax UVs` | Unknown | 输入 UV 加上视差偏移后的结果。 |
| `Offset Only` | Unknown | 只有视差产生的偏移量。 |
| `Intersection Mask` | Unknown | 只有视差产生的偏移量。 |
| `Pixel Depth Offset` | Unknown | 像素深度偏移用来和其他网格以及它们投的阴影精确相交。但会和动态阴影冲突：原始深度会把偏移后的新深度遮住。 |
| `World Position` | Float（任意） | 算上偏移后的世界坐标。可以做虚拟世界坐标贴图：把这个 Z 当顶点法线减掉（地面用 0,0,1）。 |
| `Material Complexity - Steps Debug` | Vector3 | 像素深度偏移用来和其他网格以及它们投的阴影精确相交。但会和动态阴影冲突：原始深度会把偏移后的新深度遮住。 |

## 4. 内部构成

内部节点 147 个；调用了 `CameraDirectionVector`、`ParallaxOcclusionMapping`、`TransformToZVector`、`VectorLength`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
