# A07 · 纹理采样参数 TextureSampleParameter2D

> 路径 `/Script/Engine.MaterialExpressionTextureSampleParameter2D` · 分组 纹理与采样 · 输出 6 个引脚（RGB / R / G / B / A / RGBA）
> 一句话：能在实例里换图的纹理采样；引脚名与普通 TextureSample 不同，注意。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

纹理采样的「参数版」：贴图本身可以在材质实例里替换。

同一套材质逻辑铺到几十个模型上，只有贴图不同——这时候用它。做角色皮肤、道具、建筑立面这种「一套逻辑多张图」的场景，它是唯一正确的做法。

继承自 `TextureSample`，所以采样器类型、mip、gather 这些设置都在，只是多了参数名与分组。

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 说明 |
|---|---|
| `UVs` | UV 输入。**不叫 `Coordinates`**，这是与 `TextureSample` 的第一个差别 |
| `Apply View MipBias` | 是否应用视角 mip 偏移，接布尔或常数 |

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

| 引脚 | 说明 |
|---|---|
| `RGB` | 3 通道 |
| `R` | 1 通道 |
| `G` | 1 通道 |
| `B` | 1 通道 |
| `A` | 1 通道 |
| `RGBA` | 4 通道 |

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `ParameterName` | String | `None` | 参数名。**空着就不能在实例里换图** |
| `Group` | Name | `None` | 实例面板分组 |
| `SortPriority` | Int | `32` | 组内排序 |
| `Texture` | 对象 | `DefaultTexture` | 默认贴图，实例未覆盖时用它 |
| `SamplerType` | 枚举 | `Color` | 解码方式，换图后**不会自动跟着改** |
| `SamplerSource` | 枚举 | `FromTextureAsset` | 采样器来源 |
| `ConstCoordinate` | Byte | `0` | `UVs` 未接时用的 UV 通道 |

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：多模型共用一套逻辑。** 材质里放它，参数名填 `BaseTex`。每个模型建一个实例，各自指定贴图。逻辑改了只改父材质。

**配法二：法线参数化。** `SamplerType` 定成 `Normal`，`RGB` 接 Normal。注意：实例换图时**采样器类型不会跟着贴图变**，换的是同一类型的图没问题，换成法线图就得改父材质。

**配法三：遮罩参数化。** `R` 接粗糙度，`G` 接金属度，`B` 接 AO——一张打包图三个参数，实例换图三样一起换。

**配法四：`Apply View MipBias` 接 0。** 想让贴图在任何距离都用固定 mip（比如 UI 或贴花），把这个输入接常数 0 关掉视角偏移。

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**参数名空着等于不能换图。** 实读默认 `ParameterName = None`。没填名字的参数在实例面板里不会出现，看起来「这个参数怎么改不了」。

**引脚叫 `UVs` 不叫 `Coordinates`。** 从 `TextureSample` 复制过来的人会找不到 `Coordinates` 引脚。实读确认，这是两个类各自的属性名。

**换图不改采样器类型。** 实例里换一张法线图到 `Color` 类型的参数上，光照会错但不报错。

**参数比普通采样贵一点。** 每个参数化的采样会在 shader 里占一个纹理槽位和一个参数槽位。一个材质塞十几个纹理参数，移动端会吃紧。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. `ParameterName` 填了吗？空着实例改不了。
2. UV 接的是 `UVs` 引脚吗？不是 `Coordinates`。
3. 换成法线图之后，父材质的 `SamplerType` 是 `Normal` 吗？

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionTextureSampleParameter2D` |
| 父类 | `MaterialExpressionTextureSample` |
| 分组（本工程） | 纹理与采样 |
| 输入引脚 | `UVs`、`Apply View MipBias` |
| 输出引脚 | `RGB`、`R`、`G`、`B`、`A`、`RGBA` |

| 可信度 | 引脚 / 属性 / 类路径 = 高；用途与坑 = 中低 |

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A02 纹理采样 TextureSample](A02_纹理采样_TextureSample.md)
- [A08 纹理坐标 TextureCoordinate](A08_纹理坐标_TexCoord_TextureCoordinate.md)
- [A05 标量参数 ScalarParameter](A05_标量参数_ScalarParameter.md)

</details>

<!-- footer-index -->

---

> **编号 A07** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A06 VectorParameter](A06_向量参数_VectorParameter.md) ｜ 下一篇 [A08 TextureCoordinate](A08_纹理坐标_TexCoord_TextureCoordinate.md)
