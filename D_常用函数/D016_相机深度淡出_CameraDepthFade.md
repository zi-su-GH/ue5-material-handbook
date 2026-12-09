# D016 · 相机深度淡出 CameraDepthFade

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Opacity/CameraDepthFade`
> 目录 `Engine_MaterialFunctions01/Opacity` · 3 入 1 出 · 21 个内部节点
> 引擎描述：Creates a gradient of 0 near the camera to white at Fade Length. Useful for preventing particles from camera clipping.0
> 入选依据：入度 2

---

## 1. 用途

按到相机的距离做淡出：贴近相机时 0，远了变白。防止相机穿模时看到物体内部。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Fade Length` | Scalar | — | How many units it takes to fade from 0 to 1 |
| `Fade Offset` | Scalar | — | Offsets the fade |
| `For Vertex Shader` | Static_Bool | — | Default = False. Computes depth using CameraPos instead of PixelDepth so that it is usable with WorldPositionOffset shaders |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
