# D066 · 颜色加深 Blend_ColorBurn

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_ColorBurn`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 8 个内部节点
> 引擎描述：The darker the Blend texture, the more color in the final result.  If the Blend is white, there will be no change.
> 入选依据：目录 Blends 全收

---

## 1. 用途

混合图越暗，结果颜色越浓。提亮暗部的同时保住基础色。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Blend` | Vector3 | — | `Divide`.B | Blend texture input |
| `Base` | Vector3 | — | `OneMinus#9` | Base texture input |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `OneMinus#10` | The darker the Blend texture, the more color in the final result.  If the Blend is white, there will be no change. |

## 4. 内部结构

共 8 个节点：`OneMinus` ×2、`FunctionInput` ×2、`TextureSample` ×2、`FunctionOutput` ×1、`Divide` ×1。

纹理采样节点 2 个。

全部连线（上游 → 下游.引脚）：

```
`OneMinus#10` → 输出 `Result`
`Divide` → `OneMinus#10`
`OneMinus#9` → `Divide`.A
输入 `Blend` → `Divide`.B
`TextureSample#16` → 输入 `Blend`.Preview
输入 `Base` → `OneMinus#9`
`TextureSample#15` → 输入 `Base`.Preview
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
