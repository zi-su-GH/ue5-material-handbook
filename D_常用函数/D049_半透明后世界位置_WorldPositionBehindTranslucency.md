# D049 · 半透明后世界位置 WorldPositionBehindTranslucency

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/UVs/WorldPositionBehindTranslucency`
> 目录 `Engine_MaterialFunctions02/UVs` · 2 入 1 出 · 20 个内部节点
> 引擎描述：This will recreate the scenes world position behind a translucent surface.
> 入选依据：入度 2

---

## 1. 用途

重建半透明物体背后的世界位置，做「透过玻璃看到的场景」这类效果。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `SceneDepth` | Scalar | — | `Divide`.A | Allows overriding scene depth with custom sampling. |
| `Exclude WPO Offsets` | Static_Bool | — | `StaticSwitch`.Value | False by default. |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `Add` |

## 4. 内部结构

共 20 个节点：`PixelDepth` ×2、`WorldPosition` ×2、`Subtract` ×2、`CameraPositionWS` ×2、`FunctionInput` ×2、`MaterialFunctionCall` ×2、`FunctionOutput` ×1、`SceneDepth` ×1、`Divide` ×1、`Multiply` ×1、`Add` ×1、`StaticBool` ×1、`StaticSwitch` ×1、`DotProduct` ×1。

内部调用：`CameraDirectionVector`、`WorldPositionWithScale`。

全部连线（上游 → 下游.引脚）：

```
`Add` → 输出 `Result`
输入 `SceneDepth` → `Divide`.A
`PixelDepth#1` → `Divide`.B
`Divide` → `Multiply`.A
`Subtract#40` → `Multiply`.B
`StaticSwitch` → `Subtract#40`.A
`CameraPositionWS#5` → `Subtract#40`.B
`Multiply` → `Add`.A
`CameraPositionWS#5` → `Add`.B
`StaticBool` → 输入 `Exclude WPO Offsets`.Preview
`WorldPosition#3` → `StaticSwitch`.True
`WorldPosition#7` → `StaticSwitch`.False
输入 `Exclude WPO Offsets` → `StaticSwitch`.Value
`MaterialFunctionCall#127` → `DotProduct`.A
`Subtract#15` → `DotProduct`.B
`MaterialFunctionCall#126` → `Subtract#15`.A
`CameraPositionWS#0` → `Subtract#15`.B
`SceneDepth` → 输入 `SceneDepth`.Preview
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
