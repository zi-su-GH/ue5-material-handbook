# D006 · 线性渐变 LinearGradient

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Gradient/LinearGradient`
> 目录 `Engine_MaterialFunctions01/Gradient` · 1 入 2 出 · 6 个内部节点
> 引擎描述：Uses UV Channel 0 to generate a linear gradient along the U or V axis
> 入选依据：入度 8

---

## 1. 用途

UV0 上沿 U 或 V 的 0–1 线性渐变。两者都是 `ComponentMask` 的封装，做遮罩最省事的起点。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `UV Channel` | Vector2 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `UGradient` | Gradient along U axis of UV0 |
| `VGradient` | Gradient along V axis of UV0 |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
