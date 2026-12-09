# D019 · 细节纹理 DetailTexturing

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/DetailTexturing`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 2 出 · 26 个内部节点
> 引擎描述：（引擎未填）
> 入选依据：人工判断（已有篇目）

---

## 1. 用途

在基础色和法线上叠一层高频细节，近看有颗粒、远看随 mipmap 消失。引擎无描述，按引脚实现。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Scale` | Scalar | — | — |
| `Diffuse` | Vector3 | — | — |
| `DetailDiffuse` | Texture2D | — | Should have highpass run on it and have sRGB unchecked |
| `DiffuseIntensity` | Scalar | — | — |
| `Normal` | Vector3 | — | — |
| `DetailNormal` | Texture2D | — | — |
| `NormalIntensity` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Diffuse` | Multiply against your diffuse |
| `Normal` | Add to  your normal |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
