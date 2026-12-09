# D001 · 世界对齐纹理 WorldAlignedTexture

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedTexture.uasset`
> 目录 `Engine_MaterialFunctions01/Texturing` · 6 入 3 出 · 38 个内部节点
> 一句话：按世界坐标铺贴图，物体怎么转、怎么缩放，贴图都钉在世界里不动。
> 引擎描述：Tiles a texture in worldspace

---

## 1. 用途

把贴图按世界坐标平铺。物体旋转、缩放、移动时，贴图钉在世界里不动，不会跟着物体一起转。

这是三平面映射（triplanar）的封装：沿 X、Y、Z 三个方向各投影一次，再按表面法线加权混合。所以它对不规则模型特别友好——不需要 UV，也不会出现拉伸和接缝。

地形、岩石、墙面、大型建筑这类「UV 不好展、又要求贴图在世界里连续」的物体，用它。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `World Space Normal` | Vector3 | (0, 0, 1) | 决定三个投影方向各占多少权重。默认朝上，等于只按 XY 平面铺 |
| `TextureObject` | Texture2D | 无 | 要铺的贴图对象，不是采样节点 |
| `TextureSize` | Vector3 | (64, 64, 64) | 贴图在世界里的实际尺寸，单位厘米。填 200 就是 2 米铺一次 |
| `WorldPosition` | Vector3 | (0, 0, 0) | 采样用的世界位置。不接就用像素自身位置 |
| `Export Float 4` | StaticBool | False | 打开输出带 Alpha 的四通道，关闭输出 RGB |
| `ProjectionTransitionContrast` | Scalar | 1 | 三个投影面交界处的过渡锐度，调大更硬 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `XYZ Texture` | Vector3/4 | — | 三向投影按法线混合的完整结果，最常用 |
| `XY Texture` | Vector3/4 | — | 只按 XY 平面投影，顶面用 |
| `Z Texture` | Vector3/4 | — | 只按 Z 方向投影，侧面用 |

## 4. 常用配法

**配法一：地形/岩石表面。** `TextureObject` 接一张无缝石头贴图，`TextureSize` 填 200（2 米铺一次），`World Space Normal` 接 `VertexNormalWS`，`XYZ Texture` 接 Base Color。

**配法二：只需要顶面。** 做地板、屋顶这类纯水平面，`World Space Normal` 不接（默认朝上），直接用 `XY Texture`，省掉两个方向的采样。

**配法三：只要侧面。** 墙面、悬崖用 `Z Texture`，避免顶面和侧面混在一起产生脏边。

**配法四：带 Alpha 的贴图。** `Export Float 4` 打开，输出变四通道，可以接带透明度的贴花或树叶。

## 5. 坑与自检

### 5.1 坑

**`TextureSize` 填的是世界尺寸，不是平铺次数。** 填 100 表示「这张图在世界里占 1 米」，不是「铺 100 次」。想要每米 4 次就填 25。

**`World Space Normal` 不接会退化成单向投影。** 默认 `(0,0,1)` 意味着权重全给 XY 平面，竖直面上贴图被拉伸。做地形时接 `VertexNormalWS`。

**三次采样，贵。** 内部三个 `TextureSample`，比单次采样贵三倍左右。小道具、远景物件不值得用，普通 UV 采样就够。

**世界坐标跟着物体走时会「滑」。** 这正是世界对齐的含义。要贴图跟着物体动，用 `LocalAlignedTexture` 或普通 UV。

### 5.2 自检 3 问

1. `TextureSize` 是按厘米算的世界尺寸吗？
2. 竖直面上贴图拉伸了吗？`World Space Normal` 接法线试试。
3. 这个物体值得三次采样吗？普通 UV 够用就别用。

## 6. 附录 · 元数据

| 项 | 值 |
|---|---|
| 路径 | `/Engine/Functions/Engine_MaterialFunctions01/Texturing/WorldAlignedTexture.uasset` |
| 目录 | `Engine_MaterialFunctions01/Texturing` |
| 内部节点数 | 38 |
| 输入 / 输出 | 6 / 3 |
| 可信度 | 引脚、默认值、节点数、引擎描述 = `get_material_info` 实读；配法与坑 = 经验判断 |

---

*D 系列手写 · 数据实读于 UE 5.8.4*
