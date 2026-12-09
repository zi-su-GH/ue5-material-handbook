# D022 · 按中心缩放 UV ScaleUVsByCenter

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ScaleUVsByCenter`
> 目录 `Engine_MaterialFunctions01/Texturing` · 2 入 2 出 · 16 个内部节点
> 引擎描述：（引擎未填）
> 入选依据：入度 4

---

## 1. 用途

以 UV 中心为锚点缩放，不影响其他区域的采样。做局部放大、径向缩放动画。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture Scale` | Vector2 | — | Scale factor. Default = 1 |
| `UVs` | Vector2 | — | UVs. Only need to plug in if you want a different UV channel. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `UVs` | — |
| `0-1 mask` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
