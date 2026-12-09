# D025 · 世界对齐法线 WorldAlignedNormal

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedNormal`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 4 出 · 72 个内部节点
> 引擎描述：Tiles a texture in worldspace
> 入选依据：人工判断（已有篇目）

---

## 1. 用途

法线贴图的世界对齐版，72 个节点，比贴图版重一倍。不规则模型要细节又没 UV 时用。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Normal` | Vector3 | — | — |
| `TextureObject` | Texture2D | — | — |
| `TextureSize` | Vector3 | — | Size of texture in worldspace units |
| `WorldSpace` | Static_Bool | — | This switch defaults to false. |
| `ProjectionTransitionContrast` | Scalar | — | — |
| `WorldPosition` | Vector3 | — | — |
| `Use High Quality Normals` | Static_Bool | — | Default is true. Adds ~ 20 instructions. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Z Texture` | — |
| `XY Texture` | — |
| `XYZ Texture` | — |
| `XYZFlatTop` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
