# D019 · 细节纹理 DetailTexturing

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/DetailTexturing`
> 目录 `Engine_MaterialFunctions01/Texturing` · 7 入 2 出 · 26 个内部节点
> 引擎描述：（引擎未填）
> 入选依据：人工判断（已有篇目）

---

## 1. 用途

在基础色和法线上叠一层高频细节，近看有颗粒、远看随 mipmap 消失。引擎无描述，按引脚实现。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Scale` | Scalar | — | `Multiply#9`.B | — |
| `Diffuse` | Vector3 | — | `Multiply#10`.A | — |
| `DetailDiffuse` | Texture2D | — | `TextureSample#10`.Tex | Should have highpass run on it and have sRGB unchecked |
| `DiffuseIntensity` | Scalar | — | `LinearInterpolate`.Alpha | — |
| `Normal` | Vector3 | — | `Add#6`.B | — |
| `DetailNormal` | Texture2D | — | `TextureSample#9`.Tex | — |
| `NormalIntensity` | Scalar | — | `AppendVector#5`.A、`AppendVector#5`.B | — |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Diffuse` | `Clamp` | Multiply against your diffuse |
| `Normal` | `Add#6` | Add to  your normal |

## 4. 内部结构

共 26 个节点：`FunctionInput` ×7、`Constant` ×3、`Multiply` ×3、`FunctionOutput` ×2、`Add` ×2、`TextureSample` ×2、`AppendVector` ×2、`TextureObject` ×2、`LinearInterpolate` ×1、`TextureCoordinate` ×1、`Clamp` ×1。

关键参数：`Constant` = 1；`Constant` = 0.5；`Constant` = 0。

纹理采样节点 2 个。

全部连线（上游 → 下游.引脚）：

```
`Clamp` → 输出 `Diffuse`
常量 1 → `LinearInterpolate`.A
`Add#5` → `LinearInterpolate`.B
输入 `DiffuseIntensity` → `LinearInterpolate`.Alpha
常量 0.5 → `Add#5`.A
`TextureSample#10` → `Add#5`.B
`Multiply#9` → `TextureSample#9`.UVs
输入 `DetailNormal` → `TextureSample#9`.Tex
`TextureSample#9` → `Multiply#8`.A
`AppendVector#6` → `Multiply#8`.B
`TextureCoordinate` → `Multiply#9`.A
输入 `Scale` → `Multiply#9`.B
输入 `NormalIntensity` → `AppendVector#5`.A
输入 `NormalIntensity` → `AppendVector#5`.B
`AppendVector#5` → `AppendVector#6`.A
常量 0 → `AppendVector#6`.B
`Add#6` → 输出 `Normal`
输入 `Diffuse` → `Multiply#10`.A
`LinearInterpolate` → `Multiply#10`.B
`Multiply#8` → `Add#6`.A
输入 `Normal` → `Add#6`.B
`TextureObject#1` → 输入 `DetailDiffuse`.Preview
`Multiply#9` → `TextureSample#10`.UVs
输入 `DetailDiffuse` → `TextureSample#10`.Tex
`TextureObject#4` → 输入 `DetailNormal`.Preview
`Multiply#10` → `Clamp`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
