# A04 · 菲涅尔 Fresnel

> 路径 `/Script/Engine.MaterialExpressionFresnel` · 分组 光照与阴影 · 输出 1 个 Float1
> 一句话：按视角算「正面看得少、侧面看得多」的权重，输出 0 到 1 的标量。
> 输出是标量不是颜色，这是它最容易用错的地方——很多人以为它直接出边缘光颜色。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

算出「这个像素的视线与表面法线夹角有多大」的权重：正对着看是 0，掠射（侧面）接近 1。

拿它乘颜色就是边缘发光，乘不透明度就是边缘透明，接粗糙度就是边缘更光滑。水面、玻璃、车漆边缘、卡通描边、护盾、扫描光都靠它。

**什么时候别用它**：要物理正确的反射率，用真实的 F0 计算或 `Substrate` 的 BSDF；要按距离衰减，用 `DepthFade`。Fresnel 只看角度，不看距离和光照。

---

</details>

## 2. 引脚与属性（实读）

<details open>
<summary>展开：引脚与属性（实读）</summary>

### 2.1 输入引脚

<details>
<summary>展开：输入引脚</summary>

| 引脚 | 类型 | 说明 |
|---|---|---|
| `ExponentIn` | `Float1` | 覆盖面板上的 `Exponent`。接参数就能在实例里调边缘锐度 |
| `BaseReflectFractionIn` | `Float1` | 覆盖面板上的 `BaseReflectFraction`。控制正面的基础值 |
| `Normal` | `Float3` | 替换参与计算的法线。接一张法线贴图或扰动过的法线，菲涅尔会跟着变形 |

三个输入都可以不接，用面板值。

</details>

### 2.2 输出引脚

<details>
<summary>展开：输出引脚</summary>

一个无名输出，类型 `Float1`，值域 0–1。**不是颜色，不能直接接 Base Color**——要乘一个颜色才开始看到「边缘亮」。

</details>

### 2.3 可编辑属性

<details>
<summary>展开：可编辑属性</summary>

| 属性名 | 类型 | 默认值 | 改了会怎样 |
|---|---|---|---|
| `Exponent` | `Float` | `5.0` | 边缘的锐利程度。越大边缘越窄越亮，越小越平缓 |
| `BaseReflectFraction` | `Float` | `0.04` | 正对视角时的基础反射率。0.04 是水的 F0，改大正面也会泛白 |

`BaseReflectFraction = 0.04` 不是随手填的，是水/常见电介质的菲涅尔反射率。做水面时保持默认，做金属边缘光时按需要调高。

---

</details>

</details>

## 3. 常用配法

<details>
<summary>展开：常用配法</summary>

**配法一：边缘光。** 输出乘一个 `Constant3Vector`（比如白色）→ 接 Emissive。这就是最朴素的边缘发光。乘 `Power` 或调 `Exponent` 控制粗细。

**配法二：边缘透明。** 输出接 `OneMinus` → 接 Opacity。正对时透明、侧面不透明，做出「中心透、边缘实」的玻璃感。注意这是假折射，真折射要用 Refraction 引脚。

**配法三：参数化边缘强度。** 输出乘一个 `ScalarParameter`（`RimPower` 或 `RimIntensity`），再接 Emissive。美术在实例里拉滑杆调边缘亮度，不用重编译。

**配法四：法线扰动后的菲涅尔。** 一张噪声贴图的 `RGB` 接 `Normal` 输入，边缘光会沿扰动后的法线起伏，做出水面波纹边缘、能量护盾的不规则亮边。

---

</details>

## 4. 坑与自检

<details>
<summary>展开：坑与自检</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

**以为输出是颜色。** 直接接 Base Color 出来的是一张灰白渐变，不是彩色边缘光。必须乘颜色。

**Exponent 调太大会消失。** 默认 5 已经比较窄，调到 20 以上只剩最边缘一两个像素，在远景基本看不见。做宽边缘光往 1–3 调。

**在平面材质上没有效果。** 菲涅尔依赖法线变化，一个纯平的墙面（法线处处相同）只有在视角移动时才有渐变，静止看是均匀的。做平面贴花边缘光别指望它。

**接了 `Normal` 但没算切线空间。** 传进来的法线要在世界空间。`VertexNormalWS` 是世界空间的可以用；`PixelNormalWS` 也是。但如果从法线贴图直接取，那是切线空间的，得先 `Transform` 到世界空间，否则边缘位置全错。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 输出乘颜色了吗？直接接 Base Color 只有灰白。
2. `Exponent` 在合理范围吗（做边缘光通常 1–8）？
3. 接了 `Normal` 的话，那个法线是世界空间的吗？

---

</details>

</details>

## 5. 附录 · 元数据

<details>
<summary>展开：附录 · 元数据</summary>

| 项 | 值 |
|---|---|
| 类路径 | `/Script/Engine.MaterialExpressionFresnel` |
| 父类 | `MaterialExpression` |
| 分组（本工程） | 光照与阴影 |
| 引擎菜单分类 | `Utility`（MCP 实读） |
| 输入引脚 | `ExponentIn`、`BaseReflectFractionIn`、`Normal` |
| 输出引脚 | 1 个，`Float1`，值域 0–1 |
| 可编辑属性 | `Exponent`（默认 5.0）、`BaseReflectFraction`（默认 0.04） |
| 可信度 | 引脚 / 属性 / 菜单分类 = 高；配法与坑 = 中低 |

---

</details>

## 6. 相关节点

<details>
<summary>展开：相关节点</summary>

- [A02 TextureSample](A02_纹理采样_TextureSample.md) —— 正文「一张噪声贴图的 `RGB` 接 `Normal`」，见 §3 配法四
- A20 VertexNormalWS —— 正文「`VertexNormalWS` 是世界空间的可以用」，见 §4.1
- A19 WorldPosition —— 正文涉及的世界空间转换，见 §4.1

</details>

<!-- footer-index -->

---

> **编号 A04** ｜ [主清单](../00_总纲/00_材质_清单.md) ｜ [0A 分组总览](../00_总纲/0A_节点分组总览.md) ｜ [0B 全量索引](../00_总纲/0B_单节点全量索引.md) ｜ [0C 引脚类型](../00_总纲/0C_引脚类型与数据流.md) ｜ 上一篇 [A03 LinearInterpolate](A03_线性插值_LinearInterpolate%28Lerp%29.md) ｜ 下一篇 —