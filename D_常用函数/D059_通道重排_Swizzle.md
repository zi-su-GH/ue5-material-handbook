# D059 · 通道重排 Swizzle

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/Swizzle`
> 目录 `Engine_MaterialFunctions02/Utility` · 2 入 2 出 · 14 个内部节点
> 引擎描述：（引擎未填）
> 入选依据：入度 7

---

## 1. 用途

按参数任意重排通道顺序。比 `ComponentMask` 灵活。引擎无描述。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `XY` | Vector2 | — | Input the Vector2 you want swizzled |
| `XYZ` | Vector3 | — | Input Vector3 you want Swizzled |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `YX` | — |
| `YXZ` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
