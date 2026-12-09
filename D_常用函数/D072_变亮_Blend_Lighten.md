# D072 · 变亮 Blend_Lighten

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_Lighten`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 6 个内部节点
> 引擎描述：Returns the lighter of the two values for each pixel.
> 入选依据：目录 Blends 全收

---

## 1. 用途

逐像素取两者中更亮的。做高光叠加。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Base` | Vector3 | — | Base texture input |
| `Blend` | Vector3 | — | Blend texture input |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | Returns the lighter of the two values for each pixel. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
