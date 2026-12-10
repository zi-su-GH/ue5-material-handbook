# D078 · 滤色 Blend_Screen

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_Screen`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 9 个内部节点
> 引擎描述：Inverts each texture, multiplies them together, then re-inverts the results.
> 入选依据：目录 Blends 全收

---

## 1. 用途

两者反相相乘再反相。只提亮不压暗，做光晕、玻璃反光。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Base` | Vector3 | — | `OneMinus#11` | Base texture input |
| `Blend` | Vector3 | — | `OneMinus#12` | Blend texture input |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `OneMinus#13` | Inverts each texture, multiplies them together, then re-inverts the results. |

## 4. 内部结构

共 9 个节点：`OneMinus` ×3、`FunctionInput` ×2、`TextureSample` ×2、`FunctionOutput` ×1、`Multiply` ×1。

纹理采样节点 2 个。

全部连线（上游 → 下游.引脚）：

```
`OneMinus#13` → 输出 `Result`
`TextureSample#15` → 输入 `Base`.Preview
`TextureSample#16` → 输入 `Blend`.Preview
输入 `Base` → `OneMinus#11`
输入 `Blend` → `OneMinus#12`
`OneMinus#11` → `Multiply`.A
`OneMinus#12` → `Multiply`.B
`Multiply` → `OneMinus#13`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
