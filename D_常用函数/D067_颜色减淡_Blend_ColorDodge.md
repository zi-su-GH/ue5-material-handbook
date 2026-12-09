# D067 · 颜色减淡 Blend_ColorDodge

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_ColorDodge`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 7 个内部节点
> 引擎描述：Divides the Base texture by the inverted Blend texture.
> 入选依据：目录 Blends 全收

---

## 1. 用途

用反转的混合图除基础色。强提亮，容易过曝。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Base` | Vector3 | — | Base texture input |
| `Blend` | Vector3 | — | Blend texture input |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | Divides the Base texture by the inverted Blend texture. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
