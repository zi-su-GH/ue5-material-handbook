# D025 · 世界对齐法线 WorldAlignedNormal

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedNormal`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 4 出 · 72 个内部节点
> 引擎描述：Tiles a texture in worldspace
> 入选依据：人工判断（已有篇目）

---

## 1. 用途

法线贴图的世界对齐版，72 个节点，比贴图版重一倍。不规则模型要细节又没 UV 时用。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Normal` | Vector3 | — | `Transform#0` | — |
| `TextureObject` | Texture2D | — | `TextureSample#5`.Tex、`TextureSample#0`.Tex、`TextureSample#3`.Tex 等 4 处 | — |
| `TextureSize` | Vector3 | — | `Abs#1` | Size of texture in worldspace units |
| `WorldSpace` | Static_Bool | — | `StaticSwitch#0`.Value、`StaticSwitch#2`.Value、`StaticSwitch#4`.Value 等 4 处 | This switch defaults to false. |
| `ProjectionTransitionContrast` | Scalar | — | `MaterialFunctionCall#0`.Contrast、`MaterialFunctionCall#2`.Contrast | — |
| `WorldPosition` | Vector3 | — | `Divide`.A、`MaterialFunctionCall#39`.World Position | — |
| `Use High Quality Normals` | Static_Bool | — | `StaticSwitch#1`.Value、`StaticSwitch#5`.Value、`StaticSwitch#8`.Value 等 4 处 | Default is true. Adds ~ 20 instructions. |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Z Texture` | `StaticSwitch#6` |
| `XY Texture` | `StaticSwitch#4` |
| `XYZ Texture` | `StaticSwitch#0` |
| `XYZFlatTop` | `StaticSwitch#2` |

## 4. 内部结构

共 72 个节点：`Multiply` ×10、`StaticSwitch` ×8、`ComponentMask` ×7、`FunctionInput` ×7、`Transform` ×5、`AppendVector` ×5、`FunctionOutput` ×4、`Normalize` ×4、`TextureSample` ×3、`LinearInterpolate` ×3、`MaterialFunctionCall` ×3、`Abs` ×3、`Constant` ×2、`StaticBool` ×2、`Reroute` ×2、`TextureObject` ×1、`Divide` ×1、`WorldPosition` ×1、`Constant3Vector` ×1。

关键参数：`Constant3Vector` = (-1, -1, 1)；`Constant` = 1；`Constant` = 0。

内部调用：`CheapContrast`、`WorldAlignedNormals_HighQuality`。

纹理采样节点 3 个。

连线 104 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
