# D045 · 读父级贴图信息 ms_PivotPainter2_ReturnParentTextureInfo

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter2/ms_PivotPainter2_ReturnParentTextureInfo`
> 目录 `Engine_MaterialFunctions02/PivotPainter2` · 3 入 2 出 · 10 个内部节点
> 引擎描述：用 Pivot Painter 2.0 的父级索引，读取父物体的贴图数据。
> 入选依据：入度 3

---

## 1. 用途

Pivot Painter 2 配套：读取子物体父级的贴图数据，做层级式风摆。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Parent Index As Float (See note)` | Scalar | — | `MaterialFunctionCall`.Index、`If`.A | 这个输入要求数据已是浮点形式。如果读的是「整数存成浮点」的父级索引，先用 ms_PivotPainter2_UnpackIntegerAsFloat 解码。 |
| `Texture Dimensions` | Vector2 | — | `MaterialFunctionCall`.Array Dimensions | — |
| `Current Index (see note)` | Vector3 | — | `If`.B | 只有想判断这个物体是不是别的组件的子物体时才需要接。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Parent UVs` | Float（任意） | `MaterialFunctionCall` | 返回父物体数据位置对应的 UV。 |
| `Is Child? (See note)` | Float（任意） | `ComponentMask` | 物体是子物体时输出 1，否则 0。需要把当前索引接进 current index。用 UV 引用贴图时，当前索引可以用 ms_PivotPainter2_CalculateMeshElementIndex 算。 |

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
