# D048 · 带缩放的世界位置 WorldPositionWithScale

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/WorldPositionWithScale`
> 目录 `Engine_MaterialFunctions02/Texturing` · 1 入 3 出 · 9 个内部节点
> 引擎描述：WorldPosition divided by a number and split into common configurations.
> 入选依据：入度 2

---

## 1. 用途

世界位置除以一个数再拆成多个输出。世界坐标驱动的贴图缩放。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Divisor` | Vector3 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `XYZ` | — |
| `XY` | — |
| `Z` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
