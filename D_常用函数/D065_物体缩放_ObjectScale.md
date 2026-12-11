# D065 · 物体缩放 ObjectScale

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/V2/ObjectScale`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset/V2` · 0 入 4 出 · 15 个内部节点
> 引擎描述：返回物体的 XYZ 缩放，合在一起和分开都有。不能在像素着色器里用。
> 入选依据：入度 9

---

## 1. 用途

物体的 XYZ 缩放，整体和分量各一份。按缩放做补偿计算时用。

## 2. 输入引脚（实读）

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Scale XYZ` | Float（任意） | `AppendVector#9` | 返回等于物体 XYZ 缩放的 float3。不能在像素着色器里用。 |
| `Scale X` | Float（任意） | `MaterialFunctionCall#12` | 返回等于物体 X 轴缩放的标量。不能在像素着色器里用。 |
| `Scale Y` | Float（任意） | `MaterialFunctionCall#13` | 返回等于物体 Y 轴缩放的标量。不能在像素着色器里用。 |
| `Scale Z` | Float（任意） | `MaterialFunctionCall#14` | 返回等于物体 Z 轴缩放的标量。不能在像素着色器里用。 |

## 4. 内部结构

共 15 个节点：`FunctionOutput` ×4、`Constant3Vector` ×3、`Transform` ×3、`MaterialFunctionCall` ×3、`AppendVector` ×2。

关键参数：`Constant3Vector` = (1, 0, 0)；`Constant3Vector` = (0, 1, 0)；`Constant3Vector` = (0, 0, 1)。

内部调用：`VectorLength`。

全部连线（上游 → 下游.引脚）：

```
`MaterialFunctionCall#14` → 输出 `Scale Z`
`MaterialFunctionCall#12` → 输出 `Scale X`
`MaterialFunctionCall#13` → 输出 `Scale Y`
`AppendVector#9` → 输出 `Scale XYZ`
常量 (1, 0, 0) → `Transform#12`
常量 (0, 1, 0) → `Transform#13`
常量 (0, 0, 1) → `Transform#14`
`Transform#12` → `MaterialFunctionCall#12`.Vector 3
`Transform#13` → `MaterialFunctionCall#13`.Vector 3
`Transform#14` → `MaterialFunctionCall#14`.Vector 3
`MaterialFunctionCall#12` → `AppendVector#8`.A
`MaterialFunctionCall#13` → `AppendVector#8`.B
`AppendVector#8` → `AppendVector#9`.A
`MaterialFunctionCall#14` → `AppendVector#9`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
