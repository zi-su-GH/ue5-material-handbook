# D003 · 视差遮蔽映射 ParallaxOcclusionMapping

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ParallaxOcclusionMapping.uasset`
> 目录 `Engine_MaterialFunctions01/Texturing` · 15 入 7 出 · 127 个内部节点
> 一句话：在平面上伪造真实凹凸和自阴影，靠步进射线算偏移；贵，但视觉回报高。
> 引擎描述：Parallax Occlusion Mapping uses Ray Tracing to find the correct offsets at each point. Keep in mind that the material cost will not be easily trackable using the instruction count or shader complexity view due to the nature of the loops involved. Use the debug emissive colors to get an idea of expense based on your specified Min and Max Step sizes.

---

## 1. 用途

用射线步进在平面上模拟真实的凹凸遮挡。贴图本身是平的，但视角变化时凹凸会「动」，而且能自阴影。

引擎自己的描述里有一句关键提醒：**这个函数的开销没法用指令数或 Shader Complexity 视图估算**，因为内部是循环。要看真实开销，用 `Material Complexity - Steps Debug` 输出按步数染色。

做地砖、砖墙、金属板这类「近距离会被仔细看」的表面，回报很高。远景别用。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Heightmap Texture` | Texture2D | 无 | 高度图。白高黑低 |
| `Height Ratio` | Scalar | 0.075 | 高度图相对宽度的「深度」，典型 0.05–0.1 |
| `Min Steps` | Scalar | 8 | 俯视时的步进数。俯视偏移小，步数可以少 |
| `Max Steps` | Scalar | 32 | 掠射角时的步进数。角度越斜需要的步数越多 |
| `UVs` | Vector2 | (0, 0, 0) | 采样坐标，可接世界坐标的 V2 |
| `Heightmap Channel` | Vector4 | (0,0,0,0) | 高度图用哪个通道，默认 Alpha |
| `Reference Plane` | Scalar | 1 | 视差的参照平面。1 及以上全部向下偏移，0 全部向上 |
| `Use World Coordinates` | StaticBool | False | UV 是世界坐标时打开，跳过切线→世界变换，省指令 |
| `Specify Manual Texture Size` | StaticBool | False | 仅影响像素深度偏移，手动指定贴图世界尺寸以省掉推算 |
| `Manual Texture Size` | Scalar | 1024 | 手动指定的世界尺寸，单位厘米 |
| `Render Shadows (Occlusion Mapping)` | StaticBool | False | 默认关。打开后多一次阴影遮蔽步进，性能明显上升 |
| `Shadow Steps` | Scalar | 16 | 阴影遮蔽的步进数 |
| `Shadow Penumbra` | Scalar | 1 | 阴影软硬。数值不是角度 |
| `Light Vector` | Vector3 | (1, 1, 1) | 阴影遮蔽用的光方向，建议用材质参数集合从蓝图驱动 |
| `Transform To VertexNormal` | StaticBool | True | 把结果转到顶点法线空间 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Parallax UVs` | Vector2 | — | 带视差偏移的 UV，接采样节点最常用 |
| `Pixel Depth Offset` | Vector3 | — | 像素深度偏移，让凹凸与其他物体正确相交 |
| `Offset Only` | Vector2 | — | 只输出偏移量，不叠加原 UV |
| `Shadow` | Vector1 | — | 按光方向算的阴影，黑色。要上色就乘颜色再 Clamp 到 1 |
| `Material Complexity - Steps Debug` | Vector3 | — | 调试用，按步数染色看开销分布 |
| `Tangent Light Vector` | Vector3 | — | 转到切线空间的光方向，做自定义光照用 |
| `World Position` | Vector3 | — | 带偏移的世界位置 |

## 4. 常用配法

**配法一：基础凹凸。** `Heightmap Texture` 接高度图，`Parallax UVs` 接颜色贴图和法线贴图的 UV，`Pixel Depth Offset` 接材质的同名引脚。三个输出一起用才是完整效果。

**配法二：加自阴影。** `Render Shadows` 打开，`Light Vector` 从材质参数集合喂主光方向，`Shadow` 输出乘 Base Color。代价是性能明显上升。

**配法三：世界坐标映射。** 做地形或大平面时 `Use World Coordinates` 打开，`UVs` 接世界坐标的 XY，省掉切线空间变换。

**配法四：调性能。** `Min Steps` 降到 4、`Max Steps` 降到 16，视觉上还能接受，开销减半。先用 `Material Complexity - Steps Debug` 看哪里贵。

## 5. 坑与自检

### 5.1 坑

**指令数估不出开销。** 引擎描述明说了：循环结构让指令统计失效。别拿 Shader Complexity 视图判断，用调试输出。

**`Height Ratio` 超过 0.1 会看出「悬浮」。** 典型值 0.05–0.1，填大了近看会有脱离表面的错位感。

**不开 `Pixel Depth Offset` 就没有正确相交。** 只有 UV 偏移的话，凹凸看起来是「画的」，与其他物体的接触关系是错的。

**阴影和动态阴影打架。** 引擎描述提到：原始深度会遮蔽新的偏移深度。开了 PDO 之后动态阴影可能出问题，需要实测。

**移动端基本别想。** 循环 + 多次采样，移动端 GPU 扛不住。

### 5.2 自检 3 问

1. `Pixel Depth Offset` 接了吗？不接就没有真实相交。
2. `Height Ratio` 在 0.05–0.1 之间吗？
3. 用 `Material Complexity - Steps Debug` 看过开销分布吗？

## 6. 附录 · 元数据

| 项 | 值 |
|---|---|
| 路径 | `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ParallaxOcclusionMapping.uasset` |
| 目录 | `Engine_MaterialFunctions01/Texturing` |
| 内部节点数 | 127 |
| 输入 / 输出 | 15 / 7 |
| 可信度 | 引脚、默认值、节点数、引擎描述 = `get_material_info` 实读；配法与坑 = 经验判断 |

---

*D 系列手写 · 数据实读于 UE 5.8.4*
