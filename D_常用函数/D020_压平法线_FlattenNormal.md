# D020 · 压平法线 FlattenNormal

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/FlattenNormal`
> 目录 `Engine_MaterialFunctions01/Texturing` · 2 入 1 出 · 5 个内部节点
> 引擎描述：Lerps a NormalMap with 0,0,1
> 入选依据：人工判断（已有篇目）

---

## 1. 用途

`Lerp(Normal, (0,0,1), Flatness)`，5 个节点。材质融合时衰减法线强度。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Normal` | Vector3 | — | — |
| `Flatness` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
