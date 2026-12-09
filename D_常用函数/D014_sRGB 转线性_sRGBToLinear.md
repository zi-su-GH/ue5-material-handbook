# D014 · sRGB 转线性 sRGBToLinear

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/ImageAdjustment/sRGBToLinear`
> 目录 `Engine_MaterialFunctions01/ImageAdjustment` · 1 入 1 出 · 12 个内部节点
> 引擎描述：Convert sRGB to Linear
> 入选依据：入度 5

---

## 1. 用途

把 sRGB 编码的颜色值转成线性空间。手动控制颜色空间时用，正常贴图靠采样器类型自动处理。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `sRGB` | Scalar | — | sRGB Value |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Linear` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
