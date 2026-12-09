# D064 · 风 Wind

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/Wind`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 1 入 4 出 · 12 个内部节点
> 引擎描述：Seperate outputs for wind strength, speed multiplied by time and a normalized wind vector.
> 入选依据：入度 2

---

## 1. 用途

输出风力强度、速度等四个分量，SpeedTree 与植被风摆的接口。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `WindActor` | Vector4 | — | Needs tp be replaced with the wind actor when it becomes available |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Normalized Wind Vector` | Normalize Wind Vector |
| `Wind Strength` | Returns wind strength. The magnitude of the wind vector found by calculating distance from the wind vector to 0. |
| `WindSpeed` | Wind speed multiplied by time. |
| `WindActor` | Standard WindActor node. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
