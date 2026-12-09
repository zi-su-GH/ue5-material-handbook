# D078 · 滤色 Blend_Screen

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_Screen`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 9 个内部节点
> 引擎描述：Inverts each texture, multiplies them together, then re-inverts the results.
> 入选依据：目录 Blends 全收

---

## 1. 用途

两者反相相乘再反相。只提亮不压暗，做光晕、玻璃反光。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Base` | Vector3 | — | Base texture input |
| `Blend` | Vector3 | — | Blend texture input |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | Inverts each texture, multiplies them together, then re-inverts the results. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
