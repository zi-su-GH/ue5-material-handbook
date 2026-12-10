# D062 · 组件枢轴位置 ComponentPivotLocation

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/ComponentPivotLocation`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 0 入 1 出 · 3 个内部节点
> 引擎描述：Returns the world position of the components origin.
> 入选依据：入度 4

---

## 1. 用途

输出组件原点的世界位置。与物体枢轴点不同，组件有自己的变换。

## 2. 输入引脚（实读）

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `TransformPosition` |

## 4. 内部结构

共 3 个节点：`FunctionOutput` ×1、`Constant3Vector` ×1、`TransformPosition` ×1。

关键参数：`Constant3Vector` = (0, 0, 0)。

全部连线（上游 → 下游.引脚）：

```
`TransformPosition` → 输出 `Result`
常量 (0, 0, 0) → `TransformPosition`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
