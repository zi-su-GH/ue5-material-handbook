# D066 · 颜色加深 Blend_ColorBurn

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_ColorBurn`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 8 个内部节点
> 引擎描述：The darker the Blend texture, the more color in the final result.  If the Blend is white, there will be no change.
> 入选依据：目录 Blends 全收

---

## 1. 用途

混合图越暗，结果颜色越浓。提亮暗部的同时保住基础色。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Blend` | Vector3 | — | Blend texture input |
| `Base` | Vector3 | — | Base texture input |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | The darker the Blend texture, the more color in the final result.  If the Blend is white, there will be no change. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
