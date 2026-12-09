# D070 · 排除 Blend_Exclusion

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_Exclusion`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 13 个内部节点
> 引擎描述：Halves the Blend and Base, combines them together, then partially inverts the results.
> 入选依据：目录 Blends 全收

---

## 1. 用途

类似差值但对比更弱，中点偏灰。温和的反相混合。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Base` | Vector3 | — | Base texture input |
| `Blend` | Vector3 | — | Blend texture input |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | Adds the base and blend together. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
