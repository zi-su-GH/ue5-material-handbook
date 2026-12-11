# D017 · 球冠相交 Spherical-Cap-Intersection

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Shading/Spherical-Cap-Intersection`
> 目录 `Engine_MaterialFunctions01/Shading` · 5 入 2 出 · 36 个内部节点
> 引擎描述：用数学方法算两个球冠相交的面积，给定球体遮挡物和光源角度返回遮挡比。返回的是反相值：光锥完全没被遮挡返回 1，完全遮挡返回 0，单位是度。这个函数用来离线生成静态贴图，不用于实时。
> 入选依据：入度 2

---

## 1. 用途

算两个球冠相交区域的面积，用于体积光照的球体相交。两个输出分别是相交面积与遮罩。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Angle Between Cones` | Scalar | — | `Divide#19`.A | 指向遮挡物中心的向量与光源向量的夹角，单位度。 |
| `View Occlusion Angle` | Scalar | — | `Divide#17`.A | 遮挡物造成的遮挡角。离相机越近遮挡趋近 1，越远趋近 0。单位度。 |
| `Light Source Angle` | Scalar | — | `Divide#18`.A | 只看球冠相交面积时，这个值当光源向量还是当两个锥角之一都行。用光照输出时，这个锥角决定光照比例；角度越大半影越糊。单位度。 |
| `Use Smoothstep` | Static_Bool | — | `StaticSwitch#0`.Value | 开启后用 smoothstep 近似求交，不走解析解。光源角度小于 1 度时 smoothstep 结果更干净。 |
| `Use Radians` | Static_Bool | — | `StaticSwitch#1`.Value | 默认角度按度读。开启后按弧度，省几条指令。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 | 说明 |
|---|---|---|---|
| `Illumination` | Float（任意） | `OneMinus#13` | 光锥完全没被遮挡返回 1，完全遮挡返回 0。 |
| `Area of intersection` | Unknown | `If#8` | 光锥完全没被遮挡返回 1，完全遮挡返回 0。 |

## 4. 内部结构

共 36 个节点：`Constant` ×5、`FunctionInput` ×5、`Divide` ×4、`OneMinus` ×3、`FunctionOutput` ×2、`Cosine` ×2、`MaterialFunctionCall` ×2、`Multiply` ×2、`Custom` ×2、`If` ×2、`StaticSwitch` ×2、`Min` ×1、`Max` ×1、`Subtract` ×1、`Add` ×1、`StaticBool` ×1。

关键参数：`Constant` = 2 ×2；`Constant` = 57.2958；`Constant` = 0；`Constant` = 1。

内部调用：`Pi`。

连线 53 条。节点数超过 30 不逐条列，每个输出接的是什么看 §3 的「来源」列。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
