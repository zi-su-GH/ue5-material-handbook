# D024 · 三平面相机向量 TriplanarCameraVector

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/TriplanarCameraVector`
> 目录 `Engine_MaterialFunctions01/Texturing` · 5 入 1 出 · 26 个内部节点
> 引擎描述：Applies a texture to the background, similar to a cubemap but uses the same 2d texture for all sides
> 入选依据：人工判断（已有篇目）

---

## 1. 用途

用一张 2D 贴图伪造天空盒六面。背景天空、廉价环境反射。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture` | Texture2D | — | — |
| `CameraVector` | Vector3 | — | — |
| `Tiling` | Vector3 | — | — |
| `Offset` | Vector3 | — | — |
| `AxisFadeContrast` | Scalar | — | Used to fade the seams between the 6 textures |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
