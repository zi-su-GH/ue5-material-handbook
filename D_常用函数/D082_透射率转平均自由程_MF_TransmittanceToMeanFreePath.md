# D082 · 透射率转平均自由程 MF_TransmittanceToMeanFreePath

> 路径 `/Engine/Functions/Substrate/MF_TransmittanceToMeanFreePath`
> 目录 `Substrate` · 4 入 1 出 · 49 个内部节点
> 引擎描述：Compute extinction coefficient and convert to mean free path according to OpenPBR spec. https://academysoftwarefoundation.github.io/OpenPBR/#model/dielectricbase/translucentbase
> 入选依据：入度 2

---

## 1. 用途

把消光系数换算成次表面散射的平均自由程。Substrate 分层着色用。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `TransmissionDepth` | Scalar | — | — |
| `TransmissionWeight` | Scalar | — | — |
| `TransmissionColor` | Vector3 | — | — |
| `TransmissionScatter` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `MeanFreePath` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
