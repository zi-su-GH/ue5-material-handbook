# D083 · IOR 转 F0 Substrate-IOR-To-F0

> 路径 `/Engine/Functions/Substrate/Substrate-IOR-To-F0`
> 目录 `Substrate` · 1 入 1 出 · 3 个内部节点
> 引擎描述：Convert a dieletric IOR into a F0 value.
> 入选依据：入度 6

---

## 1. 用途

把电介质的折射率换算成 F0 反射率。Substrate 里配 BSDF 用。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `IOR` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `F0` | F0 value based on input IOR |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
