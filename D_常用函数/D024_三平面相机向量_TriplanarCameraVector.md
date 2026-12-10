# D024 · 三平面相机向量 TriplanarCameraVector

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/TriplanarCameraVector`
> 目录 `Engine_MaterialFunctions01/Texturing` · 5 入 1 出 · 26 个内部节点
> 引擎描述：Applies a texture to the background, similar to a cubemap but uses the same 2d texture for all sides
> 入选依据：人工判断（已有篇目）

---

## 1. 用途

用一张 2D 贴图伪造天空盒六面。背景天空、廉价环境反射。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Texture` | Texture2D | — | `TextureSample#28`.Tex、`TextureSample#29`.Tex、`TextureSample#30`.Tex | — |
| `CameraVector` | Vector3 | — | `DotProduct#14`.A、`DotProduct#15`.A、`Multiply`.A | — |
| `Tiling` | Vector3 | — | `Multiply`.B | — |
| `Offset` | Vector3 | — | `Add`.A | — |
| `AxisFadeContrast` | Scalar | — | `MaterialFunctionCall#28`.Power、`MaterialFunctionCall#29`.Power | Used to fade the seams between the 6 textures |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Result` | `LinearInterpolate#14` |

## 4. 内部结构

共 26 个节点：`FunctionInput` ×5、`TextureSample` ×3、`ComponentMask` ×3、`LinearInterpolate` ×2、`MaterialFunctionCall` ×2、`Abs` ×2、`DotProduct` ×2、`Constant3Vector` ×2、`FunctionOutput` ×1、`CameraVectorWS` ×1、`TextureObject` ×1、`Multiply` ×1、`Add` ×1。

关键参数：`Constant3Vector` = (0, 0, 1)；`Constant3Vector` = (1, 0, 0)。

内部调用：`SCurve`。

纹理采样节点 3 个。

全部连线（上游 → 下游.引脚）：

```
`LinearInterpolate#14` → 输出 `Result`
`LinearInterpolate#15` → `LinearInterpolate#14`.A
`TextureSample#28` → `LinearInterpolate#14`.B
`MaterialFunctionCall#28` → `LinearInterpolate#14`.Alpha
`TextureSample#29` → `LinearInterpolate#15`.A
`TextureSample#30` → `LinearInterpolate#15`.B
`MaterialFunctionCall#29` → `LinearInterpolate#15`.Alpha
`ComponentMask#22` → `TextureSample#28`.UVs
输入 `Texture` → `TextureSample#28`.Tex
`Abs#14` → `MaterialFunctionCall#28`.In
输入 `AxisFadeContrast` → `MaterialFunctionCall#28`.Power
`DotProduct#14` → `Abs#14`
输入 `CameraVector` → `DotProduct#14`.A
常量 (0, 0, 1) → `DotProduct#14`.B
`Add` → `ComponentMask#22`
`ComponentMask#24` → `TextureSample#29`.UVs
输入 `Texture` → `TextureSample#29`.Tex
`ComponentMask#23` → `TextureSample#30`.UVs
输入 `Texture` → `TextureSample#30`.Tex
`Abs#15` → `MaterialFunctionCall#29`.In
输入 `AxisFadeContrast` → `MaterialFunctionCall#29`.Power
`DotProduct#15` → `Abs#15`
输入 `CameraVector` → `DotProduct#15`.A
常量 (1, 0, 0) → `DotProduct#15`.B
`Add` → `ComponentMask#23`
`Add` → `ComponentMask#24`
`TextureObject` → 输入 `Texture`.Preview
输入 `CameraVector` → `Multiply`.A
输入 `Tiling` → `Multiply`.B
输入 `Offset` → `Add`.A
`Multiply` → `Add`.B
`CameraVectorWS` → 输入 `CameraVector`.Preview
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
