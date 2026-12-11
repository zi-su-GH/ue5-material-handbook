# D031 · 切线基 TangentBasis

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/TangentBasis`
> 目录 `Engine_MaterialFunctions02` · 0 入 3 出 · 12 个内部节点
> 引擎描述：取世界空间的切线基。
> 入选依据：入度 3

---

## 1. 用途

输出世界空间的切线、副切线、法线三个向量。自定义光照、法线重算。

## 2. 输入引脚（实读）

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `X U` | Float（任意） | `Normalize#2` |
| `Y V` | Float（任意） | `Normalize#5` |
| `Z W` | Float（任意） | `Normalize#6` |

## 4. 内部结构

共 12 个节点：`FunctionOutput` ×3、`Constant3Vector` ×3、`Transform` ×3、`Normalize` ×3。

关键参数：`Constant3Vector` = (1, 0, 0)；`Constant3Vector` = (0, 1, 0)；`Constant3Vector` = (0, 0, 1)。

全部连线（上游 → 下游.引脚）：

```
`Normalize#2` → 输出 `X U`
常量 (1, 0, 0) → `Transform#0`
常量 (0, 1, 0) → `Transform#2`
`Normalize#5` → 输出 `Y V`
`Normalize#6` → 输出 `Z W`
常量 (0, 0, 1) → `Transform#4`
`Transform#0` → `Normalize#2`.VectorInput
`Transform#2` → `Normalize#5`.VectorInput
`Transform#4` → `Normalize#6`.VectorInput
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
