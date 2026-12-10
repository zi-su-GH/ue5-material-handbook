# D052 · 相机方向 CameraDirectionVector

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/CameraDirectionVector`
> 目录 `Engine_MaterialFunctions02/Utility` · 0 入 1 出 · 3 个内部节点
> 引擎描述：World space vector of the camera direction.
> 入选依据：入度 10

---

## 1. 用途

世界空间的相机朝向。与视线相关的所有效果都要它。

## 2. 输入引脚（实读）

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `Transform` |

## 4. 内部结构

共 3 个节点：`FunctionOutput` ×1、`Transform` ×1、`Constant3Vector` ×1。

关键参数：`Constant3Vector` = (0, 0, 1)。

全部连线（上游 → 下游.引脚）：

```
`Transform` → 输出 `Result`
常量 (0, 0, 1) → `Transform`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
