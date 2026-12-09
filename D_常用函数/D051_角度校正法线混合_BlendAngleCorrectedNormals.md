# D051 · 角度校正法线混合 BlendAngleCorrectedNormals

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/BlendAngleCorrectedNormals`
> 目录 `Engine_MaterialFunctions02/Utility` · 2 入 1 出 · 16 个内部节点
> 引擎描述：Corrects the normal direction of normal map that is overlayed on other normal maps. (Typically this would be a detail map.)
> 入选依据：入度 8

---

## 1. 用途

混合两张法线贴图并校正方向，避免简单相加导致的法线偏斜。做贴花叠在表面上。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `BaseNormal` | Vector3 | — | — |
| `AdditionalNormal` | Vector3 | — | Insert a tiling normal map or other normal map to blend with the base normal. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
