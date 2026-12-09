# D023 · 纹理裁剪 TextureCropping

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/TextureCropping`
> 目录 `Engine_MaterialFunctions01/Texturing` · 5 入 4 出 · 27 个内部节点
> 引擎描述：Crops a texture, useful for Emissives.  Supply the top left and bottom right corners of the crop  in 0-1 range.
> 入选依据：入度 5

---

## 1. 用途

按 UV 范围裁一块贴图出来，引擎注明「适合做自发光」。图集取图、序列帧动画。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `TextureIn` | Texture2D | — | Texture to be positioned and cropped, make sure it's Address is set to Clamp |
| `UVs` | Vector2 | — | Default value is texture coordinate 0. |
| `UpperLeftCorner` | Vector2 | — | New UV location for UV value (0,0). |
| `LowerRightCorner` | Vector2 | — | New location for uv location (1,1). |
| `ExportFloat4` | Static_Bool | — | False will export an RGB result and True will export a RGBA result. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Cropped` | 7 Instructions with parameters 2 without |
| `CroppedMasked` | 11 instructions with parameter 7 without |
| `Crop UVs` | 7 Instructions with parameters 2 without |
| `Crop Mask` | 11 instructions with parameter 7 without |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
