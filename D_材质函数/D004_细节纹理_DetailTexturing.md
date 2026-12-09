# D004 · 细节纹理 DetailTexturing

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/DetailTexturing.uasset`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 2 出 · 26 个内部节点
> 一句话：在基础色和法线上叠一层高频细节，近看有颗粒、远看自动消失。
> 引擎描述：

---

## 1. 用途

给材质加一层高频细节，解决「近看是糊的」问题。

原理是把细节贴图按更高的平铺倍数采样，用亮度调制基础色、用切线扰动调制法线。远处的 mipmap 会把细节平均掉，所以不会产生噪点。

做皮肤、布料、金属拉丝、混凝土这类「大形对了但缺微观质感」的表面。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Diffuse` | Vector3 | (0.5, 0.5, 0.5) | 基础色 |
| `Normal` | Vector3 | (0, 0, 1) | 基础法线 |
| `Scale` | Scalar | 2 | 细节的平铺倍数 |
| `NormalIntensity` | Scalar | 1 | 细节法线的强度 |
| `DiffuseIntensity` | Scalar | 1 | 细节颜色的强度 |
| `DetailDiffuse` | Texture2D | 无 | 细节颜色贴图。引擎注明：应先跑过高通、关掉 sRGB |
| `DetailNormal` | Texture2D | 无 | 细节法线贴图 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Diffuse` | Vector3 | — | 乘到基础色上 |
| `Normal` | Vector3 | — | 加到基础法线上 |

## 4. 常用配法

**配法一：标准接法。** 基础色接 `Diffuse`，基础法线接 `Normal`，`DetailDiffuse` 和 `DetailNormal` 各接一张细节图，输出的 `Diffuse`/`Normal` 接到材质上。

**配法二：只加凹凸。** `DetailDiffuse` 不接，只用 `DetailNormal`，省一张贴图采样。做磨砂金属、皮革。

**配法三：控制距离衰减。** `Scale` 调大细节更密，但远处更容易糊成一片。配合 `DetailIntensity` 按距离淡出（这个函数本身不做距离衰减，需要自己接）。

**配法四：叠多层。** 两个 `DetailTexturing` 串联，一层中频一层高频。注意每层都增加采样。

## 5. 坑与自检

### 5.1 坑

**细节贴图必须先过高通。** 引擎在 `DetailDiffuse` 的说明里写明了：`Should have highpass run on it and have sRGB unchecked`。直接用普通贴图会让基础色整体变亮或变暗。

**sRGB 必须关。** 细节图是数据不是颜色，勾了 sRGB 会二次解码，颜色偏。

**`NormalIntensity` 调大会看到重复图案。** 细节图平铺倍数高，强度大时能看出明显的网格。控制在 0.5–1.5。

**它不做距离淡出。** 名字叫细节纹理，但远处的表现靠 mipmap 自然消失。要精确控制得自己在外面接深度或距离。

### 5.2 自检 3 问

1. 细节贴图跑过高通、关了 sRGB 吗？
2. `Scale` 和模型尺寸匹配吗？小模型用 2 可能太密。
3. 近看有重复网格吗？`NormalIntensity` 降一点。

## 6. 附录 · 元数据

| 项 | 值 |
|---|---|
| 路径 | `/Engine/Functions/Engine_MaterialFunctions01/Texturing/DetailTexturing.uasset` |
| 目录 | `Engine_MaterialFunctions01/Texturing` |
| 内部节点数 | 26 |
| 输入 / 输出 | 7 / 2 |
| 可信度 | 引脚、默认值、节点数、引擎描述 = `get_material_info` 实读；配法与坑 = 经验判断 |

---

*D 系列手写 · 数据实读于 UE 5.8.4*
