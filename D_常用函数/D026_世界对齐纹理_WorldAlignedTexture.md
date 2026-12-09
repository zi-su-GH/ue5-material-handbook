# D026 · 世界对齐纹理 WorldAlignedTexture

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedTexture`
> 目录 `Engine_MaterialFunctions01/Texturing` · 6 入 3 出 · 38 个内部节点
> 引擎描述：Tiles a texture in worldspace
> 入选依据：人工判断（已有篇目）

---

## 1. 用途

按世界坐标铺贴图，物体转动贴图不动。三平面映射的封装，三次采样。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `World Space Normal` | Vector3 | — | — |
| `TextureObject` | Texture2D | — | — |
| `TextureSize` | Vector3 | — | Size of texture in worldspace units |
| `WorldPosition` | Vector3 | — | — |
| `Export Float 4` | Static_Bool | — | Default = False |
| `ProjectionTransitionContrast` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `XYZ Texture` | — |
| `XY Texture` | — |
| `Z Texture` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
