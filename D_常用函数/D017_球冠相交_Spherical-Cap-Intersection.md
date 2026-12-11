# D017 · 球冠相交 Spherical-Cap-Intersection

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Shading/Spherical-Cap-Intersection`
> 目录 `Engine_MaterialFunctions01/Shading` · 5 入 2 出 · 36 个内部节点
> 引擎描述：Mathematically computes the area of two spherecap intersections. This will return the occlusion ratio given a sphere occluder and a light angle. Returns the inverse, so it returns 1 when there was no occlusion of the light cone and 0 when there is full occlusion of the light cone. Units are specified in degrees. Note that this function is used to generate static textures for use in final shading, not meant to be used in realtime.
> 入选依据：入度 2

---

## 1. 用途

算两个球冠相交区域的面积，用于体积光照的球体相交。两个输出分别是相交面积与遮罩。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Angle Between Cones` | Scalar | — | `Divide#19`.A | This is the angle between the vector to the occluder center and the light vector. In Degrees. |
| `View Occlusion Angle` | Scalar | — | `Divide#17`.A | This is the angle of occlusion from the occluder. As the occluder gets closer to the camera, occlusion reaches 1. As the occluder gets infinitely far from the camera, the occlusion approaches 0. In Degrees. |
| `Light Source Angle` | Scalar | — | `Divide#18`.A | If you only care about the spherecap intersection area, it does not matter if you consider this a light vector or just one of the two cone angles. When using the illumination output, this cone determines the illumination fraction. A larger source angle causes a blurrier penumbra. Specified in Degrees. |
| `Use Smoothstep` | Static_Bool | — | `StaticSwitch#0`.Value | When True, area intersection will be approximated using smoothstep instead of being calculated analytically. Smoothstep gives cleaner results with small light source angles (less than 1.0). |
| `Use Radians` | Static_Bool | — | `StaticSwitch#1`.Value | By default the angles are read as degrees. This option lets you specify the angles in radians to save a few instructions or if you are just hardcore. |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Illumination` | `OneMinus#13` | Returns 1 when there was no occlusion of the light cone and 0 when there is full occlusion of the light cone. |
| `Area of intersection` | `If#8` | Returns 1 when there was no occlusion of the light cone and 0 when there is full occlusion of the light cone. |

## 4. 内部结构

共 36 个节点：`Constant` ×5、`FunctionInput` ×5、`Divide` ×4、`OneMinus` ×3、`FunctionOutput` ×2、`Cosine` ×2、`MaterialFunctionCall` ×2、`Multiply` ×2、`Custom` ×2、`If` ×2、`StaticSwitch` ×2、`Min` ×1、`Max` ×1、`Subtract` ×1、`Add` ×1、`StaticBool` ×1。

关键参数：`Constant` = 2 ×2；`Constant` = 57.2958；`Constant` = 0；`Constant` = 1。

内部调用：`Pi`。

连线 53 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
