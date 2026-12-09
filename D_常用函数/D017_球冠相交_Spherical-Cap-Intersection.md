# D017 · 球冠相交 Spherical-Cap-Intersection

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Shading/Spherical-Cap-Intersection`
> 目录 `Engine_MaterialFunctions01/Shading` · 5 入 2 出 · 36 个内部节点
> 引擎描述：Mathematically computes the area of two spherecap intersections. This will return the occlusion ratio given a sphere occluder and a light angle. Returns the inverse, so it returns 1 when there was no occlusion of the light cone and 0 when there is full occlusion of the light cone. Units are specified in degrees. Note that this function is used to generate static textures for use in final shading, not meant to be used in realtime.
> 入选依据：入度 2

---

## 1. 用途

算两个球冠相交区域的面积，用于体积光照的球体相交。两个输出分别是相交面积与遮罩。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Angle Between Cones` | Scalar | — | This is the angle between the vector to the occluder center and the light vector. In Degrees. |
| `View Occlusion Angle` | Scalar | — | This is the angle of occlusion from the occluder. As the occluder gets closer to the camera, occlusion reaches 1. As the occluder gets infinitely far from the camera, the occlusion approaches 0. In Degrees. |
| `Light Source Angle` | Scalar | — | If you only care about the spherecap intersection area, it does not matter if you consider this a light vector or just one of the two cone angles. When using the illumination output, this cone determines the illumination fraction. A larger source angle causes a blurrier penumbra. Specified in Degrees. |
| `Use Smoothstep` | Static_Bool | — | When True, area intersection will be approximated using smoothstep instead of being calculated analytically. Smoothstep gives cleaner results with small light source angles (less than 1.0). |
| `Use Radians` | Static_Bool | — | By default the angles are read as degrees. This option lets you specify the angles in radians to save a few instructions or if you are just hardcore. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Illumination` | Returns 1 when there was no occlusion of the light cone and 0 when there is full occlusion of the light cone. |
| `Area of intersection` | Returns 1 when there was no occlusion of the light cone and 0 when there is full occlusion of the light cone. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
