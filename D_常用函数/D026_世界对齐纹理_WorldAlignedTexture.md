# D026 · 世界对齐纹理 WorldAlignedTexture

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedTexture`
> 目录 `Engine_MaterialFunctions01/Texturing` · 6 入 3 出 · 38 个内部节点
> 引擎描述：Tiles a texture in worldspace
> 入选依据：人工判断（已有篇目）

---

## 1. 用途

按世界坐标铺贴图，物体转动贴图不动。三平面映射的封装，三次采样。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `World Space Normal` | Vector3 | — | `ComponentMask#7`、`ComponentMask#5` | — |
| `TextureObject` | Texture2D | — | `TextureSample#5`.Tex、`TextureSample#0`.Tex、`TextureSample#3`.Tex | — |
| `TextureSize` | Vector3 | — | `Abs#7` | Size of texture in worldspace units |
| `WorldPosition` | Vector3 | — | `Divide`.A | — |
| `Export Float 4` | Static_Bool | — | `StaticSwitch#0`.Value、`StaticSwitch#2`.Value、`StaticSwitch#4`.Value | Default = False |
| `ProjectionTransitionContrast` | Scalar | — | `MaterialFunctionCall#2`.Contrast、`MaterialFunctionCall#0`.Contrast | — |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `XYZ Texture` | `LinearInterpolate#1` |
| `XY Texture` | `LinearInterpolate#0` |
| `Z Texture` | `StaticSwitch#4` |

## 4. 内部结构

共 38 个节点：`ComponentMask` ×7、`FunctionInput` ×6、`FunctionOutput` ×3、`Abs` ×3、`TextureSample` ×3、`AppendVector` ×3、`StaticSwitch` ×3、`LinearInterpolate` ×2、`MaterialFunctionCall` ×2、`TextureObject` ×1、`Divide` ×1、`WorldPosition` ×1、`StaticBool` ×1、`VertexNormalWS` ×1、`Multiply` ×1。

内部调用：`CheapContrast`。

纹理采样节点 3 个。

连线 51 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
