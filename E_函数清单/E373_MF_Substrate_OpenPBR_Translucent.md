# E373 · MF_Substrate_OpenPBR_Translucent

> 路径 `/Engine/Functions/Substrate/MF_Substrate_OpenPBR_Translucent`
> 目录 `Substrate` · 41 入 3 出 · 247 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 41 个输入（`base_weight`、`base_color`、`base_diffuse_roughness`、`base_metalness`、`specular_weight`、`specular_color` 等），输出 3 个（`OpenPBR_FrontMaterial`、`OpacityMask`、`Refraction (IOR)`），内部 247 个节点，调用了 `MF_OpenPBR_CoatDarkening`、`MF_OpenPBR_IOR`、`MF_TransmittanceToMeanFreePath`、`Substrate-IOR-To-F0`。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `base_weight` | Scalar | — | Scalar multiplier to Base Color [ 0, 1 ] |
| `base_color` | Vector3 | — | Albedo, in the case of dielectrics or the F0 color in the case of metals. |
| `base_diffuse_roughness` | Scalar | — | Roughness of the diffuse microfacets |
| `base_metalness` | Scalar | — | Blend factor for the mixture of the metallic base with the dielectric-base [ 0, 1 ] |
| `specular_weight` | Scalar | — | Scalar multiplier to specular color [ 0, 1 ] |
| `specular_color` | Vector3 | — | Tints either the dielectric fresnel factor or the reflection albedo depending on the setting of the metallic property |
| `specular_roughness` | Scalar | — | Roughness of NDF of specular lobe |
| `specular_ior` | Scalar | — | IOR of the specular lobe (range 1 -> 3) |
| `specular_roughness_anisotropy` | Scalar | — | Anisotropy of NDF for base specular BSDF (range 0 -> 1) |
| `transmission_weight` | Scalar | — | Mix weight between transmissive and diffuse slabs [ 0, 1 ] |
| `transmission_color` | Vector3 | — | Transmission color, used to specify the extinction color of the medium [0, 1] |
| `transmission_depth` | Scalar | — | Distance traveled inside the medium by white light before its color becomes exactly TransmissionColor |
| `transmission_scatter` | Vector3 | — | Approximate scattering of the interior medium |
| `transmission_scatter_anisotropy` | Scalar | — | Transmission anisotropy (range -1 -> 1) |
| `transmission_dispersion_scale` | Scalar | — | Linearly scales the amount of dispersion. (not yet supported) |
| `transmission_dispersion_abbe_number` | Scalar | — | Physical Abbe number of the dielectric medium, describing how much the dielectric index of refraction varies across wavelengths. (not yet supported) |
| `subsurface_weight` | Scalar | — | Mix weight between subsurface and diffuse slabs [ 0, 1 ] |
| `subsurface_color` | Vector3 | — | Subsurface color, i.e. the multi-scatter albedo [0, 1] |
| `subsurface_radius` | Scalar | — | Radius of scatter (in cm) [ 0, inf ) |
| `subsurface_radius_scale` | Vector3 | — | Normalized Color (range 0 ->1) by which the radius (range 0 -> inf) is multiplied |
| `subsurface_anisotropy` | Scalar | — | Subsurface anisotropy (range -1 -> 1) |
| `coat_weight` | Scalar | — | Coverage weight of coat slab [ 0, 1 ] |
| `coat_color` | Vector3 | — | Square of normal-incidence transmittance of coat |
| `coat_roughness` | Scalar | — | Roughness of NDF of coat BSDF |
| `coat_roughness_anisotropy` | Scalar | — | Anisotropy of NDF of coat BSDF [0 , 1] |
| `coat_ior` | Scalar | — | IOR of the clearcoat (range 1 -> 3) |
| `coat_darkening` | Scalar | — | Modulates the physical coat darkening effect. |
| `fuzz_weight` | Scalar | — | Coverage weight of fuzz lobe [ 0, 1 ] |
| `fuzz_color` | Vector3 | — | Reflection albedo color of fuzz |
| `fuzz_roughness` | Scalar | — | Apparent divergence of the fuzz from the surface normal direction |
| `emission_luminance` | Scalar | — | Physical units: cd/m^2 (nits) |
| `emission_color` | Vector3 | — | Normalized color (range 0 ->1) by which the luminance (range 0 -> inf) is multiplied |
| `thin_film_weight` | Scalar | — | Coverage weight of the thin film |
| `thin_film_thickness` | Scalar | — | Thickness of the film in nm (range 0 - 1000). |
| `thin_film_ior` | Scalar | — | IOR of the film (range 1- 3) |
| `geometry_opacity` | Scalar | — | The presence weight of the entire surface, in effect an alpha mask. |
| `geometry_thin_walled` | Static_Bool | — | If true the surface is double-sided and represents an infinitesimally thin shell. Suitable for extremely geometrically thin objects such as leaves or paper. |
| `geometry_normal` | Vector3 | — | Perturbation of the 'substrate' shading normal |
| `geometry_tangent` | Vector3 | — | This parameter controls the direction of anisotropic stretching for the material |
| `geometry_coat_normal` | Vector3 | — | Perturbation of the coating shading normal |
| `geometry_coat_tangent` | Vector3 | — | This parameter controls the direction of anisotropic stretching for the material |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `OpenPBR_FrontMaterial` | Substrate |
| `OpacityMask` | Float（任意） |
| `Refraction (IOR)` | Unknown |

## 4. 内部构成

内部节点 247 个；调用了 `MF_OpenPBR_CoatDarkening`、`MF_OpenPBR_IOR`、`MF_TransmittanceToMeanFreePath`、`Substrate-IOR-To-F0`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
