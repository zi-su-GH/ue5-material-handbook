# D079 · 柔光 Blend_SoftLight

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_SoftLight`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 33 个内部节点
> 引擎描述：Softer version of Overlay, solid white or black as blend will not result in solid color.
> 入选依据：目录 Blends 全收

---

## 1. 用途

Overlay 的柔和版，对比变化温和。做微妙的光影调整。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Blend` | Vector3 | — | Blend texture input |
| `Base` | Vector3 | — | Base texture input |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | Emulates Photoshop's Overlay blend.  The order of inputs does change the result. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
