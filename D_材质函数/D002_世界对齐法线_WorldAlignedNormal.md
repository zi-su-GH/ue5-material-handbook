# D002 · 世界对齐法线 WorldAlignedNormal

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedNormal.uasset`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 4 出 · 72 个内部节点
> 一句话：法线贴图的世界对齐版，比贴图版重一倍，因为每个方向都要转回切线空间。
> 引擎描述：Tiles a texture in worldspace

---

## 1. 用途

法线贴图的世界对齐版本。同样三向投影，但每个方向采样出的法线都要做一次 `World Space to Tangent Space` 变换，所以节点数翻倍（72 对 38）。

用在不规则模型上要细节凹凸、又没有合理 UV 的场合：岩石、悬崖、废墟、地形表面。

`XYZFlatTop` 是它比贴图版多出来的输出：顶面法线压平，用在「不该有顶部起伏」的表面，比如地板和静水面。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Normal` | Vector3 | (0, 0, 1) | 物体自身的切线空间法线，参与方向转换 |
| `TextureObject` | Texture2D | 无 | 法线贴图对象 |
| `TextureSize` | Vector3 | (64, 64, 64) | 世界尺寸（厘米），同贴图版 |
| `WorldPosition` | Vector3 | (0, 0, 0) | 采样位置 |
| `WorldSpace` | StaticBool | False | 输入法线是否已是世界空间。默认按切线空间处理 |
| `Use High Quality Normals` | StaticBool | True | 高质量路径，引擎标注「增加约 20 条指令」 |
| `ProjectionTransitionContrast` | Scalar | 1 | 交界过渡锐度 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `XYZ Texture` | Vector3 | — | 三向混合的完整法线 |
| `XY Texture` | Vector3 | — | 顶面投影 |
| `Z Texture` | Vector3 | — | 侧面投影 |
| `XYZFlatTop` | Vector3 | — | 顶面压平的版本，做地板、水面 |

## 4. 常用配法

**配法一：配 D001 一起用。** `WorldAlignedTexture` 出颜色，本函数出法线，两张贴图的 `TextureSize` 必须填一样的值，否则凹凸和颜色错位。

**配法二：地板。** 用 `XYZFlatTop` 输出，顶面完全平整，只有侧面有细节。做铺砖地面、静水面。

**配法三：降质量换性能。** `Use High Quality Normals` 关掉，走 `Normalize` 粗算，省约 20 条指令。远景物件可以关。

**配法四：法线已是世界空间时。** `WorldSpace` 打开，跳过切线空间转换，省几条指令。从其他世界空间节点来的法线用这个。

## 5. 坑与自检

### 5.1 坑

**比贴图版贵得多。** 72 个节点、三次采样加三次空间变换。移动端慎用，桌面端也别大面积铺。

**`TextureSize` 和 D001 不一致会导致凹凸错位。** 两个函数的尺寸参数必须相同，这是最常见的搭配错误。

**`Use High Quality Normals` 默认开着。** 引擎注释写「增加约 20 条指令」，但关掉后斜面上的法线会有可见的偏差。近景别关。

**`Normal` 输入不是让你接贴图的。** 它接的是物体自身的切线空间法线，用来参与方向转换。贴图走 `TextureObject`。

### 5.2 自检 3 问

1. `TextureSize` 和配对的 `WorldAlignedTexture` 一致吗？
2. 近景还是远景？远景可以关 `Use High Quality Normals`。
3. 需要顶面平整吗？需要就用 `XYZFlatTop`。

## 6. 附录 · 元数据

| 项 | 值 |
|---|---|
| 路径 | `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedNormal.uasset` |
| 目录 | `Engine_MaterialFunctions01/Texturing` |
| 内部节点数 | 72 |
| 输入 / 输出 | 7 / 4 |
| 可信度 | 引脚、默认值、节点数、引擎描述 = `get_material_info` 实读；配法与坑 = 经验判断 |

---

*D 系列手写 · 数据实读于 UE 5.8.4*
