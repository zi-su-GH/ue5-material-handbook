# D084 · 色相偏移 HueShift

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/HueShift`
> 目录 `Engine_MaterialFunctions02` · 2 入 1 出 · 9 个内部节点
> 引擎描述：调整图像的色相。
> 入选依据：用户指定（入度 1，不满足前三条规则）

---

## 1. 用途

绕灰轴旋转 RGB 向量来偏移色相，百分比 0–1 对应色相环一整圈。9 个节点，保亮度但值域会越界。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 |
|---|---|---|---|
| `Texture` | Vector3 | — | `RotateAboutAxis`.Position、`Add`.B |
| `Hue Shift Percentage` | Scalar | — | `RotateAboutAxis`.RotationAngle |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 来源 |
|---|---|---|
| `Result` | Float（任意） | `Add` |

## 4. 内部结构

共 9 个节点：`Constant3Vector` ×2、`FunctionInput` ×2、`FunctionOutput` ×1、`Normalize` ×1、`RotateAboutAxis` ×1、`Constant` ×1、`Add` ×1。

关键参数：`Constant3Vector` = (1, 1, 1)；`Constant3Vector` = (0, 1, 0)；`Constant` = 0。

全部连线（上游 → 下游.引脚）：

```
`Add` → 输出 `Result`
常量 (1, 1, 1) → `Normalize`.VectorInput
`Normalize` → `RotateAboutAxis`.NormalizedRotationAxis
输入 `Hue Shift Percentage` → `RotateAboutAxis`.RotationAngle
常量 0 → `RotateAboutAxis`.PivotPoint
输入 `Texture` → `RotateAboutAxis`.Position
`RotateAboutAxis` → `Add`.A
输入 `Texture` → `Add`.B
常量 (0, 1, 0) → 输入 `Texture`.Preview
```

### 角度怎么算

`RotateAboutAxis` 的 `Period` 属性实读为 `1.0`，编译期代码是 `Angle = RotationAngle × 2π / Period`（`MaterialExpressions.cpp` 的 `UMaterialExpressionRotateAboutAxis::Compile`）。所以百分比直接对应色相环的圈数：

| 百分比 | 角度 | 纯红 (1,0,0) 的结果 |
|---|---|---|
| 0.0833 | 30° | (0.911, 0.333, −0.244) |
| 0.25 | 90° | (0.333, 0.911, −0.244) |
| 0.3333 | 120° | (0, 1, 0) 纯绿 |
| 0.6667 | 240° | (0, 0, 1) 纯蓝 |
| 1.0 | 360° | 回到纯红 |

数字用 Rodrigues 公式手算，与源码的角度映射一致。把 `Period` 设成 3，则 1.0 只转 120°。

### RotateAboutAxis 后面为什么还要 Add 原色

`RotateAboutAxis` 的 HLSL 返回的是**偏移量**不是旋转后的位置（`MaterialTemplate.ush` 结尾 `return R - UAxis;`）。上面链路里 `RotateAboutAxis → Add.A`、`Texture → Add.B` 那两步，就是把偏移加回原位置，得到的才是旋转后的颜色。拆掉 `Add` 会拿到「新色 − 原色」的差值，一半是负数。

### 值域会越界，这是它最大的问题

旋转保持 RGB 三通道之和不变（绕灰轴转的性质），但单个通道会跑出 0–1。上表里 30° 就有负通道，50%（180°）时 R 是 −0.333。负值在材质输出阶段被截断，饱和度高的纯色在中段会掉通道、偏色，不是平滑转色相。

要值域安全的色相偏移，用 `RgbToHsv` → 改 H → `HsvToRgb` 自己接，那两个节点都在菜单里（MCP 实测可添加）。本函数胜在便宜（9 个节点）和保亮度，适合调色板轮换、假色、HUD 微调，不适合大面积纹理的整体调色。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
