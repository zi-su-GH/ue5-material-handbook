# D020 · 压平法线 FlattenNormal

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/FlattenNormal`
> 目录 `Engine_MaterialFunctions01/Texturing` · 2 入 1 出 · 5 个内部节点
> 引擎描述：把法线图和 (0,0,1) 插值。
> 入选依据：人工判断（已有篇目）

---

## 1. 用途

`Lerp(Normal, (0,0,1), Flatness)`，5 个节点。材质融合时衰减法线强度。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Normal` | Vector3 | — | `LinearInterpolate`.A |
| `Flatness` | Scalar | — | `LinearInterpolate`.Alpha |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `Result` | Float（任意） | `LinearInterpolate` |

## 4. 内部结构

共 5 个节点：`FunctionInput` ×2、`FunctionOutput` ×1、`LinearInterpolate` ×1、`Constant3Vector` ×1。

关键参数：`Constant3Vector` = (0, 0, 1)。

全部连线（上游 → 下游.引脚）：

```
`LinearInterpolate` → 输出 `Result`
输入 `Normal` → `LinearInterpolate`.A
常量 (0, 0, 1) → `LinearInterpolate`.B
输入 `Flatness` → `LinearInterpolate`.Alpha
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
