# D053 · 相机向量（带位移选项） CameraVectorWithWPOOptions

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/CameraVectorWithWPOOptions`
> 目录 `Engine_MaterialFunctions02/Utility` · 1 入 1 出 · 10 个内部节点
> 引擎描述：Retrieves the camera vector with or without vertex shader offsets.
> 入选依据：入度 2

---

## 1. 用途

取相机向量，可选是否计入顶点位移。开了 WPO 的物体需要对应选项才准。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Use World Position Offsets` | Static_Bool | — | `StaticSwitch`.Value | Defaults to true |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `Normalize` |

## 4. 内部结构

共 10 个节点：`WorldPosition` ×2、`Subtract` ×2、`FunctionOutput` ×1、`CameraPositionWS` ×1、`Normalize` ×1、`StaticBool` ×1、`StaticSwitch` ×1、`FunctionInput` ×1。

全部连线（上游 → 下游.引脚）：

```
`Normalize` → 输出 `Result`
`CameraPositionWS` → `Subtract#18`.A
`WorldPosition#29` → `Subtract#18`.B
`StaticSwitch` → `Normalize`.VectorInput
`CameraPositionWS` → `Subtract#19`.A
`WorldPosition#30` → `Subtract#19`.B
`Subtract#18` → `StaticSwitch`.True
`Subtract#19` → `StaticSwitch`.False
输入 `Use World Position Offsets` → `StaticSwitch`.Value
`StaticBool` → 输入 `Use World Position Offsets`.Preview
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
