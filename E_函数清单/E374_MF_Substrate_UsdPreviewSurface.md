# E374 · MF_Substrate_UsdPreviewSurface

> 路径 `/Engine/Functions/Substrate/MF_Substrate_UsdPreviewSurface`
> 目录 `Substrate` · 15 入 4 出 · 109 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 15 个输入（`diffuseColor`、`emissiveColor`、`specularColor`、`metallic`、`roughness`、`clearcoat` 等），输出 4 个（`Occlusion`、`Refraction (IOR)`、`Displacement`、`Substrate UsdPreviewSurface`），内部 109 个节点，调用了 `Substrate-IOR-To-F0`。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `diffuseColor` | Vector3 | — | Parameter used as diffuseColor when using the specular workflow, when using metallic workflow this is interpreted as albedo. |
| `emissiveColor` | Vector3 | — | Emissive component. |
| `specularColor` | Vector3 | — | Used only in the specular workflow. Specular color to be used. This is the color at 0 incidence. Edge color is assumed white. Transition between the two colors according to Schlick fresnel approximation. |
| `metallic` | Scalar | — | Used only in the metalness workflow. 1 for metallic surfaces and 0 for non-metallic. - If metallic is 1, then both F0 (reflectivity at 0 degree incidence) and edge F90 reflectivity will simply be the Albedo. - If metallic is 0, then Albedo is ignored in the calculation of F0 and F90; F0 is derived from ior via ( (1-ior)/(1+ior) )^2 and F90 is white. In between, we interpolate. |
| `roughness` | Scalar | — | Roughness for the specular lobe. The value ranges from 0 to 1, which goes from a perfectly specular surface at 0.0 to maximum roughness of the specular lobe. This value is usually squared before use with a GGX or Beckmann lobe. |
| `clearcoat` | Scalar | — | Second specular lobe amount. The color is white. |
| `clearcoatRoughness` | Scalar | — | Roughness for the second specular lobe. |
| `opacity` | Scalar | — | When opacity is 1.0 then the gprim is fully opaque, if it is smaller than 1.0 then the prim is translucent, when it is 0 the gprim is fully transparent. Fully transparent objects will still receive a lighting response when the opacityMode is transparent, however they will not receive any lighting when the opacityMode is set to presence. |
| `opacityMode` | Scalar | — | This input dictates how materials with zero opacity are interpreted and takes one of two inputs: transparent or presence. When the value is transparent materials with zero opacity still receive a lighting response as, for example, perfectly clear glass still has a specular response. However, when set to presence these materials will not receive any lighting and thus they always serve as cutouts. |
| `opacityThreshold` | Scalar | — | The opacityThreshold input is useful for creating geometric cut-outs based on the opacity input. A value of 0.0 indicates that no masking is applied to the opacity input, while a value greater than 0.0 indicates that rendering of the surface is limited to the areas where the opacity is greater or equal to that value. A classic use of opacityThreshold is to create a leaf from an opacity input texture, in that case the threshold determines the parts of the opacity texture that will be fully transparent and not receive lighting. Note that when opacityThreshold is greater than zero, the opacity values less than the opacityThreshold will not be rendered, and the opacity values greater than or equal to the opacityThreshold will be fully visible. Thus, the opacityThreshold serves as a switch for how the opacity input is interpreted; this “translucent or masked” behavior is common in engines and renderers, and makes the UsdPreviewSurface easier to interchange. Recreating a translucent material that also provides a zero opacity-based mask, can be achieved by setting opacityThreshold to zero and opacityMode to presence. |
| `ior` | Scalar | — | Index of Refraction to be used for translucent objects and objects with specular components, including the clearcoat if clearcoat > 0. |
| `normal` | Vector3 | — | Expects normal in tangent space [(-1,-1,-1), (1,1,1)]This means your texture reader implementation should provide data to this node that is properly scaled and readyto be consumed as a tangent space normal. |
| `displacement` | Scalar | — | Displacement in the direction of the normal. |
| `occlusion` | Scalar | — | Occlusion signal. This provides extra information about theocclusion of different parts of the mesh that this material is appliedto. Occlusion only makes sense as a surface-varying signal, andpathtracers will likely choose to ignore it. An occlusion value of 0.0means the surface point is fully occluded by other parts of the surface,and a value of 1.0 means the surface point is completely unoccluded byother parts of the surface. |
| `useSpecularWorkflow` | Scalar | — | This node can fundamentally operate in two modes : Specular workflow where you provide a texture/value to the specularColor input. Or, Metallic workflow where you provide a texture/value to the metallic input. Depending on the 0 or 1 value of this parameter, the following parameters are conditionally enabled: -useSpecularWorkflow = 1: (Specular workflow) -useSpecularWorkflow = 0: (Metalness workflow) |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Occlusion` | Float（任意） |
| `Refraction (IOR)` | Unknown |
| `Displacement` | Float（任意） |
| `Substrate UsdPreviewSurface` | Substrate |

## 4. 内部构成

内部节点 109 个；调用了 `Substrate-IOR-To-F0`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
