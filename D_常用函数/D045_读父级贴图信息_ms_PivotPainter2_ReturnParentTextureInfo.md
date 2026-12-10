# D045 · 读父级贴图信息 ms_PivotPainter2_ReturnParentTextureInfo

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_ReturnParentTextureInfo`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 3 入 2 出 · 10 个内部节点
> 引擎描述：Read a parent sub object's texture data using Pivot Painter 2.0 parent index integer as float texture data.
> 入选依据：入度 3

---

## 1. 用途

Pivot Painter 2 配套：读取子物体父级的贴图数据，做层级式风摆。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Parent Index As Float (See note)` | Scalar | — | `MaterialFunctionCall`.Index、`If`.A | This input assumes that the data is in FLOAT form. If you're reading from a parent index int as float texture please first decode the asset using MaterialFunction'/Engine/Functions/Engine_MaterialFunctions02/ms_PivotPainter2_UnpackIntegerAsFloat.ms_PivotPainter2_UnpackIntegerAsFloat'. |
| `Texture Dimensions` | Vector2 | — | `MaterialFunctionCall`.Array Dimensions | — |
| `Current Index (see note)` | Vector3 | — | `If`.B | Providing this value is only nessesary if one would like to determine if this asset is a child of another component. |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Parent UVs` | `MaterialFunctionCall` | Returns the UV coordinates for the parent object's data location. |
| `Is Child? (See note)` | `ComponentMask` | Returns 1 if the object is a child of another object. Returns 0 otherwise. This requires that the current index be entered in the current index input. The current index can be found using the ms_PivotPainter2_CalculateMeshElementIndex material function if you are referencing your textures using the models uvs. |

## 4. 内部结构

共 10 个节点：`FunctionInput` ×3、`FunctionOutput` ×2、`Constant` ×2、`MaterialFunctionCall` ×1、`If` ×1、`ComponentMask` ×1。

关键参数：`Constant` = 1；`Constant` = 0。

内部调用：`2dArrayLookupByIndex`。

全部连线（上游 → 下游.引脚）：

```
输入 `Parent Index As Float (See note)` → `MaterialFunctionCall`.Index
输入 `Texture Dimensions` → `MaterialFunctionCall`.Array Dimensions
`MaterialFunctionCall` → 输出 `Parent UVs`
输入 `Parent Index As Float (See note)` → `If`.A
输入 `Current Index (see note)` → `If`.B
常量 1 → `If`.A > B
常量 0 → `If`.A == B
常量 1 → `If`.A < B
`ComponentMask` → 输出 `Is Child? (See note)`
`If` → `ComponentMask`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
