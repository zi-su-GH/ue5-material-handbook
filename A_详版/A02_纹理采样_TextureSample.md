# A02 · 纹理采样 TextureSample

> 路径 `/Script/Engine.MaterialExpressionTextureSample` · 分组 纹理与采样 · 输出 6 个引脚（RGB / R / G / B / A / RGBA）
> 一句话：把一张贴图按 UV 读成颜色值；材质里除了常量和参数，所有像素级细节都从这里来。
> 六个输出引脚是它最容易被忽略的部分——多数人只用 RGB，其实 R/G/B/A 能直接拆。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

在材质图里读一张贴图。输入 UV（不接就用默认的 UV0），输出颜色。

它是纹理这条路的总入口：颜色贴图、法线贴图、遮罩贴图、数据贴图全走它，区别只在 `SamplerType` 选什么。

**什么时候别用它**：贴图要在实例里换，用 `TextureSampleParameter2D`；只需要贴图对象本身（喂给 Custom 节点或函数输入），用 `TextureObject`；要做通道打包的复杂遮罩，先想清楚是不是可以不采样。

---

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Coordinates` | `Float2` | 不接 = UV0 | UV 输入。接 `TextureCoordinate`、`Panner`、`Rotator` 都在这一格 |
| `TextureObject` | 贴图对象 | 不接 = 用节点上选的 `Texture` | 用 `TextureObject` 节点动态喂贴图时接这里 |
| `MipValue` | `Float1` | 不接 = 按硬件算 | 只在 `MipValueMode` 非 `None` 时生效 |
| `CoordinatesDX` | `Float2` | — | 只在 `MipValueMode = Derivative` 时生效，自定义 U 方向导数 |
| `CoordinatesDY` | `Float2` | — | 同上，V 方向 |
| `AutomaticViewMipBiasValue` | `Float1` | — | 只在 `AutomaticViewMipBias` 关掉后生效，手动指定视角 mip 偏移 |

三个 `MipValue` 相关引脚在默认设置下是隐藏的，改了模式才出现。找不到它们不是 bug，见 0E。

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

| 引脚 | 通道 | 说明 |
|---|---|---|
| `RGB` | 3 | 最常用，接 Base Color / Emissive |
| `R` | 1 | 单通道，做遮罩首选 |
| `G` | 1 | 同上 |
| `B` | 1 | 同上 |
| `A` | 1 | Alpha 通道；贴图没 Alpha 时是 1 |
| `RGBA` | 4 | 四通道，用于需要 Alpha 的场合 |

**直接用 `R`/`G`/`B` 比用 `RGB` 再接 `ComponentMask` 省一个节点**，编译出来是一样的。这是本节点最实用的一条。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `Texture` | 贴图对象 | 无 | 采样的贴图。空着时输出黑色 |
| `SamplerType` | `MaterialSamplerType` | `SAMPLERTYPE_Color` | 解码方式，法线必须切 `Normal`，详见 0D §6 |
| `MipValueMode` | `TextureMipValueMode` | `TMVM_None` | 见 0D §7；`None` 时 `MipValue` 引脚不出现 |
| `SamplerSource` | `ESamplerSourceMode` | `SSM_FromTextureAsset` | 采样器来源：贴图自带 / 共享 Wrap / 共享 Clamp |
| `GatherMode` | `ETextureGatherMode` | `TGM_None` | gather 采样（一次取 4 个 texel），做双线性手动插值时用 |
| `AutomaticViewMipBias` | `Bool` | `True` | 自动算视角 mip 偏移；关掉才能手填 |
| `IsDefaultMeshpaintTexture` | `Bool` | `False` | 网格绘制默认贴图标记，一般不动 |

---

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：颜色贴图 → 基础色。** `TextureSample`（`SamplerType = Color`）的 `RGB` → Base Color。`Roughness` 和 `Metallic` 用同一张图的 `A` 和 `B` 通道（通道打包），省采样器。

**配法二：法线贴图 → 法线。** `SamplerType` 一定切 `Normal`，`RGB` → Normal。切错类型的光照是「软塌塌但不报错」，最难查。

**配法三：UV 变换。** `TextureCoordinate`（UTiling / VTiling 填重复次数）→ `Panner`（SpeedX / SpeedY 控流速）→ `TextureSample` 的 `Coordinates`。流水、传送带的标准链。

**配法四：双层叠加。** 两张 `TextureSample` 用 `LinearInterpolate` 混，Alpha 接顶点色的 `R`。地形、道路边缘的常用写法。

---

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**法线贴图选错采样器类型。** 选 `Color` 会做 sRGB 解码，法线值全偏。表现是光照「不对但说不上哪不对」，而且没人会怀疑采样器类型。查法线问题的第一步永远是看这个下拉。

**采样器超限。** 一个材质里 `TextureSample` 数量超过平台上限（PC 一般 16 个左右，具体看 shader model），编译直接失败。报错指向 shader 编译，不指向节点数——十几个采样节点堆在一起时先数一遍。

**贴图没 Alpha 时 `A` 输出 1，不是 0。** 用 `A` 当遮罩但贴图是 RGB 格式，结果是全 1（全保留）。做遮罩用单独一张灰度图的 `R`，别指望 `A`。

**`SamplerSource` 改了会触发采样器重建。** 同一张图在不同材质里用不同 `SamplerSource`（比如一个 Wrap 一个 Clamp），引擎会当成两个采样器，浪费槽位。项目里统一约定。

**用 `Coordinates` 接世界位置会被拉伸。** 世界位置是三通道，接 `Float2` 输入会丢 Z。做世界对齐贴图要先用 `ComponentMask` 取 XY，或者接 `WorldPosition` 后再做投影运算。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. `SamplerType` 和贴图类型对上了吗？法线 = `Normal`，颜色 = `Color`，遮罩 = `LinearGrayscale` 或 `Masks`。
2. 这个材质里采样节点一共几个？超过十个就往打包通道的方向改。
3. 输出没变化，是贴图空着（输出黑）还是 UV 接错了（采样到空白区域）？

---

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionTextureSample` |
| 父类 | `MaterialExpressionTextureBase` |
| 分组（本工程） | 纹理与采样 |
| 引擎菜单分类 | `Texture`（MCP 实读） |
| 输入引脚 | `Coordinates`、`TextureObject`、`MipValue`、`CoordinatesDX`、`CoordinatesDY`、`AutomaticViewMipBiasValue` |
| 输出引脚 | `RGB`、`R`、`G`、`B`、`A`、`RGBA` |
| 关键属性 | `SamplerType`（默认 `Color`）、`MipValueMode`（默认 `None`）、`SamplerSource`（默认 `FromTextureAsset`）、`GatherMode`（默认 `None`）、`AutomaticViewMipBias`（默认 `True`） |
| 可信度 | 引脚 / 属性 / 菜单分类 = 高；坑与配法 = 中低 |

---

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- A07 TextureSampleParameter2D —— 正文「用 `TextureSampleParameter2D`」，见 §1
- A08 TextureCoordinate —— 正文「接 `TextureCoordinate`」，见 §3 配法三
- A09 Panner —— 正文「`Panner`（SpeedX / SpeedY 控流速）」，见 §3 配法三
- [A03 LinearInterpolate](A03_线性插值_LinearInterpolate%28Lerp%29.md) —— 正文「用 `LinearInterpolate` 混」，见 §3 配法四
- A15 ComponentMask —— 正文「用 `RGB` 再接 `ComponentMask`」，见 §2.2

</details>

<!-- footer-index -->

---

> **编号 A02** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A01 Constant3Vector](A01_常量三通道_Constant3Vector.md) ｜ 下一篇 [A03 LinearInterpolate](A03_线性插值_LinearInterpolate%28Lerp%29.md)