# D010 · 三维球面渐变 SphereGradient-3D

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/SphereGradient-3D`
> 目录 `Engine_MaterialFunctions01/Gradient` · 6 入 3 出 · 82 个内部节点
> 引擎描述：生成一个渐变，表示以指定点为中心的球体深度。
> 入选依据：目录 Gradient 全收

---

## 1. 用途

按三维向量算球面深度，用于世界空间的球体。做球形光源、护盾的球面衰减。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Location` | Vector3 | — | `Add#37`.A | — |
| `Offset` | Vector3 | — | `Add#37`.B | — |
| `Radius` | Scalar | — | `Multiply#50`.A、`Multiply#50`.B、`Multiply#52`.A 等 5 处 | — |
| `Calculate Camera Inside` | Static_Bool | — | `StaticSwitch#1`.Value、`StaticSwitch#6`.Value | 相机在内部且要用真实世界深度求交时，需要多做计算。 |
| `Depth Biased Alpha` | Static_Bool | — | `StaticSwitch#5`.Value | 相机在球体内部时要多做计算才能求交，只在需要时开。 |
| `FadeDistance` | Scalar | — | `Divide#7`.B | 相机在球体内部时要多做计算才能求交，只在需要时开。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `Result 0-1` | Float（任意） | `Multiply#0` |
| `Result Diameter` | Float（任意） | `Multiply#1` |
| `Result Radius` | Float（任意） | `Multiply#3` |

## 4. 内部结构

共 82 个节点：`Multiply` ×13、`Subtract` ×9、`CameraPositionWS` ×7、`FunctionInput` ×6、`Constant` ×5、`Add` ×4、`Distance` ×4、`CameraVectorWS` ×4、`FunctionOutput` ×3、`Divide` ×3、`If` ×3、`StaticSwitch` ×3、`SquareRoot` ×2、`DotProduct` ×2、`ActorPositionWS` ×2、`Custom` ×2、`StaticBool` ×2、`MaterialFunctionCall` ×2、`Normalize` ×1、`Clamp` ×1、`SceneDepth` ×1、`Abs` ×1、`Min` ×1、`Max` ×1。

关键参数：`Constant` = 0 ×4；`Constant` = 1。

内部调用：`CameraDirectionVector`、`WorldPositionBehindTranslucency`。

连线 106 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
