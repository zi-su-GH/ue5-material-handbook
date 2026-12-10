# D016 · 相机深度淡出 CameraDepthFade

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Opacity/CameraDepthFade`
> 目录 `Engine_MaterialFunctions01/Opacity` · 3 入 1 出 · 21 个内部节点
> 引擎描述：Creates a gradient of 0 near the camera to white at Fade Length. Useful for preventing particles from camera clipping.0
> 入选依据：入度 2

---

## 1. 用途

按到相机的距离做淡出：贴近相机时 0，远了变白。防止相机穿模时看到物体内部。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Fade Length` | Scalar | — | `Divide#2`.B、`Divide#3`.B | How many units it takes to fade from 0 to 1 |
| `Fade Offset` | Scalar | — | `Subtract#3`.B、`Subtract#4`.B | Offsets the fade |
| `For Vertex Shader` | Static_Bool | — | `StaticSwitch`.Value | Default = False. Computes depth using CameraPos instead of PixelDepth so that it is usable with WorldPositionOffset shaders |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `Clamp` |

## 4. 内部结构

共 21 个节点：`Subtract` ×3、`FunctionInput` ×3、`Divide` ×2、`FunctionOutput` ×1、`WorldPosition` ×1、`CameraPositionWS` ×1、`PixelDepth` ×1、`Clamp` ×1、`Custom` ×1、`StaticSwitch` ×1、`StaticBool` ×1、`Normalize` ×1、`Constant3Vector` ×1、`Transform` ×1、`DotProduct` ×1、`Multiply` ×1。

关键参数：`Constant3Vector` = (0, 0, -1)。

全部连线（上游 → 下游.引脚）：

```
`Clamp` → 输出 `Result`
`PixelDepth` → `Subtract#3`.A
输入 `Fade Offset` → `Subtract#3`.B
`Subtract#3` → `Divide#2`.A
输入 `Fade Length` → `Divide#2`.B
`StaticSwitch` → `Clamp`
`CameraPositionWS` → `Subtract#1`.A
`WorldPosition` → `Subtract#1`.B
`Multiply` → `Subtract#4`.A
输入 `Fade Offset` → `Subtract#4`.B
`Subtract#4` → `Divide#3`.A
输入 `Fade Length` → `Divide#3`.B
`Subtract#1` → `Custom`.x
`Divide#3` → `StaticSwitch`.True
`Divide#2` → `StaticSwitch`.False
输入 `For Vertex Shader` → `StaticSwitch`.Value
`StaticBool` → 输入 `For Vertex Shader`.Preview
`Subtract#1` → `Normalize`.VectorInput
常量 (0, 0, -1) → `Transform`
`Normalize` → `DotProduct`.A
`Transform` → `DotProduct`.B
`Custom` → `Multiply`.A
`DotProduct` → `Multiply`.B
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
