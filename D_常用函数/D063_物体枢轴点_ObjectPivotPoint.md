# D063 · 物体枢轴点 ObjectPivotPoint

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/ObjectPivotPoint`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 0 入 2 出 · 5 个内部节点
> 引擎描述：Returns the object's pivot point in world space. This is not compatible with the pixel shader.
> 入选依据：入度 2

---

## 1. 用途

物体枢轴的世界位置，两个输出分别是位置和是否有效的标记。

## 2. 输入引脚（实读）

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Object Pivot Location` | `TransformPosition#6` | Returns the object's pivot point in world space. This only works with the vertex shader. |
| `Mesh Particle Pivot Location` | `TransformPosition#0` | Returns the object's pivot point in world space. This only works with the vertex shader. |

## 4. 内部结构

共 5 个节点：`FunctionOutput` ×2、`TransformPosition` ×2、`Constant3Vector` ×1。

关键参数：`Constant3Vector` = (0, 0, 0)。

全部连线（上游 → 下游.引脚）：

```
`TransformPosition#6` → 输出 `Object Pivot Location`
常量 (0, 0, 0) → `TransformPosition#6`
常量 (0, 0, 0) → `TransformPosition#0`
`TransformPosition#0` → 输出 `Mesh Particle Pivot Location`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
