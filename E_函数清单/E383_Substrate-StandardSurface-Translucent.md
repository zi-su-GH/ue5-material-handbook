# E383 · Substrate-StandardSurface-Translucent

> 路径 `/Engine/Functions/Substrate/Substrate-StandardSurface-Translucent`
> 目录 `Substrate` · 41 入 3 出 · 227 个内部节点
> 菜单可见：true

## 1. 用途

Translucent Standard Surface

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `base` | Scalar | — | Multiplier on the intensity of the diffuse reflection. |
| `base_color` | Vector3 | — | Color of the diffuse reflection. |
| `diffuse_roughness` | Scalar | — | Roughness of the diffuse reflection. Higher values cause the surface to appear flatter and darker. |
| `metalness` | Scalar | — | Specifies how metallic the material appears. At its maximum, the surface behaves like a metal, using fully specular reflection. |
| `specular` | Scalar | — | Multiplier on the intensity of the specular reflection. |
| `specular_color` | Vector3 | — | Color tint on the specular reflection. |
| `specular_roughness` | Scalar | — | The roughness of the specular reflection. Lower numbers produce sharper reflections, higher numbers produce blurrier reflections. |
| `thin_walled` | Static_Bool | — | If true the surface is double-sided and represents an infinitely thin shell. Suitable for thin objects such as tree leaves or paper. |
| `specular_IOR` | Scalar | — | Index of refraction for specular reflection. |
| `specular_anisotropy` | Scalar | — | The directional bias of reflected and transmitted light resulting in materials appearing rougher or glossier in certain directions. |
| `specular_rotation` | Scalar | — | Rotation of the axis of specular anisotropy around the surface normal. |
| `transmission` | Scalar | — | Transmission of light through the surface for materials such as glass or water. The greater the value the more transparent the material. |
| `transmission_color` | Vector3 | — | Color tint on the transmitted light. |
| `transmission_depth` | Scalar | — | Specifies the distance light travels inside the material before its becomes exactly the transmission color |
| `transmission_scatter` | Vector3 | — | — |
| `transmission_extra_roughness` | Scalar | — | Additional roughness on top of specular roughness. Positive values blur refractions more than reflections, and negative values blur refractions less. |
| `transmission_dispersion` | Scalar | — | Dispersion amount, describing how much the index of refraction varies across wavelengths. (not supported) |
| `subsurface` | Scalar | — | The blend between diffuse reflection and subsurface scattering. A value of 1.0 indicates full subsurface scattering and a value 0 for diffuse reflection only. |
| `subsurface_color` | Vector3 | — | The color of the subsurface scattering effect. |
| `subsurface_radius` | Vector3 | — | The mean free path. The distance which light can travel before being scattered inside the surface. |
| `subsurface_scale` | Scalar | — | Scalar weight for the subsurface radius value. |
| `subsurface_anisotropy` | Scalar | — | The direction of subsurface scattering. 0 scatters light evenly, positive values scatter forward and negative values scatter backward. |
| `coat` | Scalar | — | The weight of a reflective clear-coat layer on top of the material. Use for materials such as car paint or an oily layer. |
| `coat_color` | Vector3 | — | The color of the clear-coat layer's transparency. |
| `coat_roughness` | Scalar | — | The roughness of the clear-coat reflections. The lower the value, the sharper the reflection. |
| `coat_IOR` | Scalar | — | The index of refraction of the clear-coat layer. |
| `coat_anisotropy` | Scalar | — | The amount of directional bias, or anisotropy, of the clear-coat layer. |
| `coat_rotation` | Scalar | — | The rotation of the anisotropic effect of the clear-coat layer. |
| `coat_normal` | Vector3 | — | Input normal for clear-coat layer |
| `coat_affect_color` | Scalar | — | Controls the saturation of diffuse reflection and subsurface scattering below the clear-coat. |
| `coat_affect_roughness` | Scalar | — | Controls the roughness of the specular reflection in the layers below the clear-coat. |
| `sheen` | Scalar | — | The weight of a sheen layer that can be used to approximate microfibers or fabrics such as velvet and satin. |
| `sheen_color` | Vector3 | — | The color of the sheen layer. |
| `sheen_roughness` | Scalar | — | The roughness of the sheen layer. |
| `emission` | Scalar | — | The amount of emitted incandescent light. |
| `emission_color` | Vector3 | — | The color of the emitted light. |
| `thin_film_thickness` | Scalar | — | The thickness of the thin film layer on a surface. Use for materials such as multitone car paint or soap bubbles. |
| `thin_film_IOR` | Scalar | — | The index of refraction of the medium surrounding the material. |
| `opacity` | Scalar | — | The opacity of the entire material. |
| `normal` | Vector3 | — | Input geometric normal |
| `tangent` | Vector3 | — | Input geometric tangent |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Substrate StandardSurface Opaque` | Substrate |
| `Geometry Opacity` | Float（任意） |
| `Refraction (IOR)` | Unknown |

## 4. 内部构成

内部节点 227 个；调用了 `MF_SchlickInternal`、`MF_TransmittanceToMeanFreePath`、`Substrate-IOR-To-F0`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
