# D084 · 色相偏移 HueShift

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/HueShift`
> 目录 `Engine_MaterialFunctions02` · 2 入 1 出 · 9 个内部节点
> 引擎描述：Adjusts the hue of an image.
> 入选依据：用户指定（入度 1，不满足前三条规则）

---

## 1. 用途

绕灰轴旋转 RGB 向量来偏移色相，百分比 0–1 对应色相环一整圈。9 个节点，保亮度但值域会越界。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture` | Vector3 | — | — |
| `Hue Shift Percentage` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

### 它到底做什么

不是 HSV 空间里转色相，是把 RGB 当三维向量、绕灰轴 `(1,1,1)/√3` 旋转。旋转轴就是灰度方向，所以灰色输入原样输出，红绿蓝互相转。9 个内部节点的实读连线：

```
Texture ────────────────→ RotateAboutAxis.Position
Texture ────────────────→ Add.B
Constant3Vector(1,1,1) ─→ Normalize ─→ RotateAboutAxis.NormalizedRotationAxis
Hue Shift Percentage ───→ RotateAboutAxis.RotationAngle
Constant(0) ────────────→ RotateAboutAxis.PivotPoint
RotateAboutAxis ────────→ Add.A
Add ────────────────────→ FunctionOutput.Result
Constant3Vector(0,1,0) ─→ FunctionInput(Texture).Preview（只喂预览色，不参与计算）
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

`RotateAboutAxis` 的 HLSL 返回的是**偏移量**不是旋转后的位置（`MaterialTemplate.ush` 结尾 `return R - UAxis;`）。`Add` 那一步把偏移加回原位置，得到的才是旋转后的颜色。拆掉它会拿到「新色 − 原色」的差值，一半是负数。

### 值域会越界，这是它最大的问题

旋转保持 RGB 三通道之和不变（绕灰轴转的性质），但单个通道会跑出 0–1。上表里 30° 就有负通道，50%（180°）时 R 是 −0.333。负值在材质输出阶段被截断，饱和度高的纯色在中段会掉通道、偏色，不是平滑转色相。

要值域安全的色相偏移，用 `RgbToHsv` → 改 H → `HsvToRgb` 自己接，那两个节点都在菜单里（MCP 实测可添加）。本函数胜在便宜（9 个节点）和保亮度，适合调色板轮换、假色、HUD 微调，不适合大面积纹理的整体调色。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑见 §4*
