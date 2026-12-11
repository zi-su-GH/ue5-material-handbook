# D085 · 贴图随机变化 TextureVariation

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Texturing/TextureVariation`
> 目录 `Engine_MaterialFunctions03/Texturing` · 9 入 5 出 · 119 个内部节点
> 引擎描述：Gives Texture UV variation that can be used to break up tiling of repetitive textures. It is designed to use displacement maps to create an intersection based on height, and then does a temporal dither. This avoids needing to pass in every texture to be randomized as a texture object and instead the "Shifted UVs" output can be used for regular texture samples. Make sure to set texture samples to MipValueMode: Derivative. Additional Parameters such as Dithering and Scale Variance can be adjusted by creating a material instance of this material.
> 入选依据：用户指定（Texturing 目录 119 节点，expose 可拖出）

---

## 1. 用途

给平铺贴图加随机偏移、旋转、缩放，用高度图决定格子交界处谁压谁，再用抖动过渡，输出改好的 UV。解决「一张图铺满地面，凑近看出 8×8 重复」的问题。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Heightmap` | Texture2D | — | `Reroute#6` | This should contain a Texture Object with a Displacement map. Make sure to specify the Height Channel to match your texture. |
| `UVs` | Vector2 | — | 输出 `Raw UVs`、`Divide#0`.A | The base input UVs |
| `Variation Scale` | Scalar | — | `Divide#0`.B | This is how large the variation pattern should be relative to the base texture. |
| `Variation Levels` | Scalar | — | `Multiply#5`.B | This inputs allows you to change how many random variation bands there are. |
| `Heightmap Influence` | Scalar | — | `Multiply#7`.A | How much the displacement affects the blend edge location. |
| `Mask Channel` | Vector4 | — | `DotProduct`.B | Which channel to use |
| `Random Rotation and Scale` | Static_Bool | — | `StaticSwitch#0`.Value、`StaticSwitch#1`.Value | Whether to randomly rotate the texture samples. When enabled, this can cause issues with anisotropic Mip Maps. If this causes issues, consider using the function "Compute Mip Level" as an alternative to DDX,DDY. |
| `Use Dither` | Static_Bool | — | `StaticSwitch#2`.Value | Enabling Dither uses a pattern to alternate between layers in a way that Temporal Anti Aliasing can smooth out. |
| `HQ Edge Comparison` | Static_Bool | — | `StaticSwitch#3`.Value | Reads a second displacement sample so that at cell boundaries, both heights will be used when making a height comparison for a more accurate intersection. When false, only one displacement value is used. |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Shifted UVs` | `ComponentMask#10` | The randomly shifted UVs. Plug this pin into your texture UVs. |
| `Raw UVs` | 输入 `UVs` | To fix mip map artifacts, set your texture samples to MipValueMode: Derivative and use DDX, DDY from this Raw UVs pin. This will ensure the mip maps are calculated from clean unmodified UVs. |
| `DDX` | `DDX#0` | — |
| `Random Offset` | `LinearInterpolate#7` | This is the random UV offset given to each random sample. The B channel contains the raondom Rotation used to fix up Normals. |
| `DDY` | `DDY#0` | — |

## 4. 内部结构

共 119 个节点：`Reroute` ×28、`Multiply` ×10、`FunctionInput` ×9、`Add` ×8、`ComponentMask` ×7、`ScalarParameter` ×7、`Constant` ×6、`FunctionOutput` ×5、`TextureSample` ×5、`Subtract` ×5、`MaterialFunctionCall` ×4、`StaticSwitch` ×4、`Divide` ×3、`StaticBool` ×3、`LinearInterpolate` ×2、`DDX` ×2、`DDY` ×2、`TextureObject` ×1、`TextureSampleParameter2D` ×1、`Floor` ×1、`Frac` ×1、`ShaderStageSwitch` ×1、`Round` ×1、`Saturate` ×1、`DotProduct` ×1、`AppendVector` ×1。

关键参数：`Constant` = 1000；`Constant` = 0 ×2；`Constant` = 0.5 ×3；参数 `RandomVariationPattern`；参数 `Random Offset Variation` = 8；参数 `Texture Variation Dithering` = 0.2；参数 `Texture Variation Height VS Mip` = 0；参数 `Random Scale Variation` = -0.5 / -0.3（同名节点默认值不一致）；参数 `Random Stripe Offset` = 9。

内部调用：`DitherTemporalAA`、`TextureVariation_RotateUV`、`WorldPosition-XY`。

纹理采样节点 6 个。

连线 144 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

### 它解决什么问题

一张贴图平铺多次，凑近看能看出格子重复。这个函数给每个格子随机的偏移、旋转、缩放，用高度图比较交界处两格的高度决定谁压谁，再用抖动在两个候选之间过渡。

关键在于**它输出的是 UV，不是颜色**。所以它不关心你贴的是石头还是砖，把 `Shifted UVs` 接到采样节点上就是随机化的采样。引擎原文：`designed to use displacement maps to create an intersection based on height, and then does a temporal dither`。

### 内部 6 个参数（实读，材质实例里可改）

| 参数名 | 类型 | 默认值 | 作用 |
|---|---|---|---|
| `RandomVariationPattern` | Texture2D 参数 | `LowResBlurredNoise` | 随机图案，决定格子怎么切 |
| `Random Offset Variation` | Scalar 参数 | `8` | 偏移幅度（内部接了 2 处） |
| `Random Scale Variation` | Scalar 参数 | `-0.5` / `-0.3` | 缩放幅度（同名两处，默认值不一致） |
| `Random Stripe Offset` | Scalar 参数 | `9` | 条带错位量 |
| `Texture Variation Dithering` | Scalar 参数 | `0.2` | 抖动强度 |
| `Texture Variation Height VS Mip` | Scalar 参数 | `0` | 高度比较与 mip 的取舍 |

引擎描述里那句「Additional Parameters ... can be adjusted by creating a material instance」指的就是这 6 个（5 个标量 + 1 张贴图）。用这个函数时先建材质实例，否则只能改默认值。

### 输入怎么接

| 引脚 | 引擎说明 | 实操 |
|---|---|---|
| `Heightmap` | 放位移图，注意通道要匹配 | 灰度高度图，通道用 `Mask Channel` 选 |
| `UVs` | 基础 UV | 一般接 `TexCoord`，也可以接世界坐标的 XY |
| `Variation Scale` | 变化图案相对基础贴图多大 | 内部是 `UVs / Variation Scale`，值越大格子越大 |
| `Variation Levels` | 有多少条随机带 | 内部是 `× Variation Levels`，整数效果好 |
| `Heightmap Influence` | 位移影响交界位置的强度 | 0 时边界按几何中线切，1 时完全按高度切 |
| `Mask Channel` | 用哪个通道 | 内部接 `DotProduct.B`，与高度采样做点积；取 R 通道传 `(1,0,0,0)` |
| `Random Rotation and Scale` | 是否随机旋转 | 开了会和各向异性 mip 打架，见下面「坑」 |
| `Use Dither` | 用图案在两层间交替 | 靠 TAA 抹平 |
| `HQ Edge Comparison` | 读第二次高度采样 | 只在格子边界需要精确比较时开，代价是多一次采样 |

### 输出怎么接

`Shifted UVs` 是主输出，接采样节点的 UVs。

`Raw UVs` 配合 `DDX` / `DDY` 是修正 mip 的关键：把贴图采样节点的 `MipValueMode` 设成 `Derivative`，DDX/DDY 接这两个输出。这样 mip 级别用未偏移的干净 UV 算，接缝处不会跳 mip。引擎在 `Raw UVs` 的说明里写了这句，照做就行。

`Random Offset` 的 B 通道存了这次用的随机旋转角，修正法线贴图方向时要用。配套函数 `TextureVariation_RotateNormals` 就是干这个的。

### 接入步骤

1. 采样节点 → `MipValueMode` 设 `Derivative`
2. `Shifted UVs` → 采样节点的 UVs
3. `Raw UVs` 的 DDX/DDY → 采样节点的 DDX / DDY
4. 有法线贴图：`Random Offset` 的 B 通道 + `TextureVariation_RotateNormals` 把法线转回去
5. 高度图接 `Heightmap`，`Mask Channel` 选通道
6. 建材质实例，调那 6 个参数

### 坑

**不开 Derivative 会出接缝。** mip 按偏移后的 UV 算，格子边界处 mip 级别突变，出现一条模糊带。这是最容易踩的一个，引擎在 `Raw UVs` 的说明里专门提了。

**随机旋转和各向异性 mip 冲突。** 引擎原文：`When enabled, this can cause issues with anisotropic Mip Maps. If this causes issues, consider using the function "Compute Mip Level" as an alternative to DDX,DDY`。开了旋转又用各向异性过滤，斜面上会糊。

**HQ Edge Comparison 的代价是第二次采样。** 只影响格子边界的比较精度，不是全局精度。119 个节点已经够重，不差这一下但要心里有数。

**Dither 依赖 TAA。** 它靠时域抗锯齿把抖动图案抹平，关掉 TAA 或截单帧会看到噪点。

**`Random Scale Variation` 有两个同名节点，默认值一个 -0.5、一个 -0.3。** 材质里同名参数会合并成一个，实例里只有一个值能改，两个节点同时用它。所以这个 -0.3 只是编辑时的残留，不生效。

**内部 119 个节点、28 个 Reroute。** 想改逻辑基本没法在图里手动追踪，调参数就够了。要拆开看某一段，从 §3 的来源列顺藤摸瓜。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
