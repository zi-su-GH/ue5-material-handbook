# D045 · 读父级贴图信息 ms_PivotPainter2_ReturnParentTextureInfo

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_ReturnParentTextureInfo`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 3 入 2 出 · 10 个内部节点
> 引擎描述：Read a parent sub object's texture data using Pivot Painter 2.0 parent index integer as float texture data.
> 入选依据：入度 3

---

## 1. 用途

Pivot Painter 2 配套：读取子物体父级的贴图数据，做层级式风摆。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Parent Index As Float (See note)` | Scalar | — | This input assumes that the data is in FLOAT form. If you're reading from a parent index int as float texture please first decode the asset using MaterialFunction'/Engine/Functions/Engine_MaterialFunctions02/ms_PivotPainter2_UnpackIntegerAsFloat.ms_PivotPainter2_UnpackIntegerAsFloat'. |
| `Texture Dimensions` | Vector2 | — | — |
| `Current Index (see note)` | Vector3 | — | Providing this value is only nessesary if one would like to determine if this asset is a child of another component. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Parent UVs` | Returns the UV coordinates for the parent object's data location. |
| `Is Child? (See note)` | Returns 1 if the object is a child of another object. Returns 0 otherwise. This requires that the current index be entered in the current index input. The current index can be found using the ms_PivotPainter2_CalculateMeshElementIndex material function if you are referencing your textures using the models uvs. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
