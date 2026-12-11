# E007 · WorldAlignedBlend

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/AlphaBlend/WorldAlignedBlend`
> 目录 `Engine_MaterialFunctions01/AlphaBlend` · 6 入 3 出 · 55 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 6 个输入（`In Explicit Normal`、`In World Vector`、`Blend Sharpness`、`Blend Bias`、`Clamped?`、`Alpha`），输出 3 个（`Alpha`、`w/ Explicit Normal`、`w/Vertex Normals`），内部 55 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `In Explicit Normal` | Vector3 | — | Explicit Normal. Useful for when blending normal maps and you still want a noisy blend |
| `In World Vector` | Vector3 | — | Vector for Blend. Default = 0,0,1 |
| `Blend Sharpness` | Scalar | — | Blend Sharpness. Increasing this will cause the alpha to be brighter facing the vector. |
| `Blend Bias` | Scalar | — | Shift the alpha either up or down. |
| `Clamped?` | Static_Bool | — | Only needed when you want to use this data downstream to modulate another alpha and negatives values are desired. |
| `Alpha` | Scalar | — | Lets you specify an alpha to apply on top of the world. Good use would be a Vertex Color.Default= 1 which means no alpha. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Alpha` | Unknown | Default Output uses PixelNormalWS. Gives the best result but won't allow you to blend normal maps, since it would be a reentrant expression. Use one of the other two outputs for blending Normals. |
| `w/ Explicit Normal` | Unknown | Useful if you want a specific normal map to affect the blend. Useful if you need the added detail and need to blend a normal map. For a cliff/grass material use this and specify the Rock's normal on the input side. |
| `w/Vertex Normals` | Unknown | The simplest blend that will only be based on the mesh's vertices, not any normal maps. Will work anywhere. |

## 4. 内部构成

内部节点 55 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
