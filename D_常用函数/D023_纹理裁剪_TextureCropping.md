# D023 · 纹理裁剪 TextureCropping

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/TextureCropping`
> 目录 `Engine_MaterialFunctions01/Texturing` · 5 入 4 出 · 27 个内部节点
> 引擎描述：Crops a texture, useful for Emissives.  Supply the top left and bottom right corners of the crop  in 0-1 range.
> 入选依据：入度 5

---

## 1. 用途

按 UV 范围裁一块贴图出来，引擎注明「适合做自发光」。图集取图、序列帧动画。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `TextureIn` | Texture2D | — | `TextureSample`.Tex | Texture to be positioned and cropped, make sure it's Address is set to Clamp |
| `UVs` | Vector2 | — | `Add`.A | Default value is texture coordinate 0. |
| `UpperLeftCorner` | Vector2 | — | `Subtract`.B、`Multiply#26`.B | New UV location for UV value (0,0). |
| `LowerRightCorner` | Vector2 | — | `Subtract`.A | New location for uv location (1,1). |
| `ExportFloat4` | Static_Bool | — | `StaticSwitch`.Value | False will export an RGB result and True will export a RGBA result. |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Cropped` | `StaticSwitch` | 7 Instructions with parameters 2 without |
| `CroppedMasked` | `Multiply#30` | 11 instructions with parameter 7 without |
| `Crop UVs` | `Divide` | 7 Instructions with parameters 2 without |
| `Crop Mask` | `Multiply#28` | 11 instructions with parameter 7 without |

## 4. 内部结构

共 27 个节点：`FunctionInput` ×5、`FunctionOutput` ×4、`Multiply` ×3、`SphereMask` ×2、`Constant` ×2、`ComponentMask` ×2、`Divide` ×1、`Subtract` ×1、`Add` ×1、`TextureCoordinate` ×1、`TextureSample` ×1、`TextureObject` ×1、`StaticBool` ×1、`AppendVector` ×1、`StaticSwitch` ×1。

关键参数：`Constant` = 0.5；`Constant` = -1。

纹理采样节点 1 个。

全部连线（上游 → 下游.引脚）：

```
`Multiply#30` → 输出 `CroppedMasked`
`StaticSwitch` → `Multiply#30`.A
`Multiply#28` → `Multiply#30`.B
`SphereMask#14` → `Multiply#28`.A
`SphereMask#16` → `Multiply#28`.B
`ComponentMask#81` → `SphereMask#16`.A
常量 0.5 → `SphereMask#16`.B
常量 0.5 → `SphereMask#16`.Radius
`Divide` → `ComponentMask#81`
`Add` → `Divide`.A
`Subtract` → `Divide`.B
输入 `LowerRightCorner` → `Subtract`.A
输入 `UpperLeftCorner` → `Subtract`.B
输入 `UVs` → `Add`.A
`Multiply#26` → `Add`.B
常量 -1 → `Multiply#26`.A
输入 `UpperLeftCorner` → `Multiply#26`.B
`ComponentMask#79` → `SphereMask#14`.A
常量 0.5 → `SphereMask#14`.B
常量 0.5 → `SphereMask#14`.Radius
`Divide` → `ComponentMask#79`
`Divide` → `TextureSample`.UVs
输入 `TextureIn` → `TextureSample`.Tex
`TextureObject` → 输入 `TextureIn`.Preview
`StaticSwitch` → 输出 `Cropped`
`Divide` → 输出 `Crop UVs`
`Multiply#28` → 输出 `Crop Mask`
`TextureCoordinate` → 输入 `UVs`.Preview
`StaticBool` → 输入 `ExportFloat4`.Preview
`TextureSample` → `AppendVector`.A
`TextureSample` → `AppendVector`.B
`AppendVector` → `StaticSwitch`.True
`TextureSample` → `StaticSwitch`.False
输入 `ExportFloat4` → `StaticSwitch`.Value
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
