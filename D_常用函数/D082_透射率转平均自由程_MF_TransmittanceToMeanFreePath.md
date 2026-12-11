# D082 · 透射率转平均自由程 MF_TransmittanceToMeanFreePath

> 路径 `/Engine/Functions/Substrate/MF_TransmittanceToMeanFreePath`
> 目录 `Substrate` · 4 入 1 出 · 49 个内部节点
> 引擎描述：Compute extinction coefficient and convert to mean free path according to OpenPBR spec. https://academysoftwarefoundation.github.io/OpenPBR/#model/dielectricbase/translucentbase
> 入选依据：入度 2

---

## 1. 用途

把消光系数换算成次表面散射的平均自由程。Substrate 分层着色用。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `TransmissionDepth` | Scalar | — | `Divide#4`.B、`NamedRerouteDeclaration#2` |
| `TransmissionWeight` | Scalar | — | `NamedRerouteDeclaration#4` |
| `TransmissionColor` | Vector3 | — | `NamedRerouteDeclaration#1` |
| `TransmissionScatter` | Vector3 | — | `Divide#4`.A |

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `MeanFreePath` | `If#0` |

## 4. 内部结构

共 49 个节点：`NamedRerouteUsage` ×11、`NamedRerouteDeclaration` ×10、`FunctionInput` ×4、`Divide` ×3、`Subtract` ×3、`If` ×3、`Constant3Vector` ×3、`Min` ×2、`LinearInterpolate` ×2、`FunctionOutput` ×1、`Logarithm` ×1、`MaterialFunctionCall` ×1、`Add` ×1、`Reroute` ×1、`Max` ×1、`SubstrateTransmittanceToMFP` ×1、`Multiply` ×1。

关键参数：`Constant3Vector` = (0, 0, 0)；`Constant3Vector` = (1, 1, 1)；`Constant3Vector` = (0, 0, 0)。

内部调用：`BreakOutFloat3Components`。

连线 52 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
