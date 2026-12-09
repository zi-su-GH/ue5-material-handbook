# D006 · 纹理裁剪 TextureCropping

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/TextureCropping.uasset`
> 目录 `Engine_MaterialFunctions01/Texturing` · 5 入 4 出 · 27 个内部节点
> 一句话：按 UV 范围裁一块贴图出来，做图集取用、局部发光。
> 引擎描述：Crops a texture, useful for Emissives.  Supply the top left and bottom right corners of the crop  in 0-1 range.

---

## 1. 用途

把贴图的一块区域按 UV 范围裁出来，平铺到整个模型上。

典型用途是从图集里取一个图标：贴图是一整张 4×4 的图标表，用这个函数把某一个格子裁出来单独用。

引擎的描述提到 `useful for Emissives`——做发光图标、UI 元素时特别顺手。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `TextureIn` | Texture2D | 无 | 要裁的贴图。引擎注明：Address 必须设成 Clamp |
| `UpperLeftCorner` | Vector2 | (0, 0) | 裁剪框左上角，UV 的 (0,0) 落在这里 |
| `LowerRightCorner` | Vector2 | (1, 1) | 裁剪框右下角，UV 的 (1,1) 落在这里 |
| `UVs` | Vector2 | (0, 0) | 输入的 UV，默认 UV0 |
| `ExportFloat4` | StaticBool | False | False 输出 RGB，True 输出 RGBA |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Cropped` | Vector3/4 | — | 裁剪后的贴图，引擎标注 7 条指令（有参数）/ 2 条（无参数） |
| `CroppedMasked` | Vector3/4 | — | 裁剪 + 遮罩，框外透明。11 / 7 条指令 |
| `Crop UVs` | Vector2 | — | 裁剪后的 UV，可以喂给别的采样 |
| `Crop Mask` | Scalar | — | 裁剪框的遮罩，框内 1 框外 0 |

## 4. 常用配法

**配法一：图集取图标。** 4×4 图集里取第 2 行第 3 列：`UpperLeftCorner` 填 `(0.5, 0.25)`、`LowerRightCorner` 填 `(0.75, 0.5)`。

**配法二：带遮罩的贴花。** 用 `CroppedMasked`，框外自动透明，直接接 Emissive + Opacity。

**配法三：只取 UV。** `Crop UVs` 输出接给别的采样节点，让多张贴图共用同一块裁剪区域。

**配法四：动画。** `UpperLeftCorner` / `LowerRightCorner` 接参数，做图集动画（序列帧）。

## 5. 坑与自检

### 5.1 坑

**贴图 Address 必须是 Clamp。** 引擎明确写了。用 Wrap 会在框外重复采样，裁剪边缘出现隔壁图块的碎片。

**坐标是 UV 的 0–1，不是像素。** 一张 1024 的图取中间 256 像素，要填 0.25–0.75，不是 256–768。

**`UpperLeftCorner` 的 Y 方向要看清。** UV 的 V 轴在 UE 里是向下的，左上角填 `(0,0)` 对应贴图左上。填反了会上下颠倒。

**`CroppedMasked` 比 `Cropped` 贵。** 引擎标注 11 条对 7 条指令。不需要遮罩就用 `Cropped`。

### 5.2 自检 3 问

1. 贴图的 Address 是 Clamp 吗？
2. 填的是 UV 的 0–1 还是像素坐标？
3. 需要框外透明吗？不需要就用 `Cropped` 省指令。

## 6. 附录 · 元数据

| 项 | 值 |
|---|---|
| 路径 | `/Engine/Functions/Engine_MaterialFunctions01/Texturing/TextureCropping.uasset` |
| 目录 | `Engine_MaterialFunctions01/Texturing` |
| 内部节点数 | 27 |
| 输入 / 输出 | 5 / 4 |
| 可信度 | 引脚、默认值、节点数、引擎描述 = `get_material_info` 实读；配法与坑 = 经验判断 |

---

*D 系列手写 · 数据实读于 UE 5.8.4*
