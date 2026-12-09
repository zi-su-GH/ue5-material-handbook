# D018 · 计算 Mip 级别 ComputeMipLevel

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/ComputeMipLevel`
> 目录 `Engine_MaterialFunctions01/Texturing` · 2 入 1 出 · 15 个内部节点
> 引擎描述：（引擎未填）
> 入选依据：入度 3

---

## 1. 用途

按 UV 的屏幕导数算当前像素的 mip 级别，输出标量。手动控制采样精度时用。引擎这条没有描述。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture Size` | Vector2 | — | Custom Mip math needs to know the size of your texture in Pixels |
| `UVs` | Vector2 | — | UVs to compute Mips from |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `MipLevel` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
