# D072 · 变亮 Blend_Lighten

> 路径 `/Engine/Functions/Engine_MaterialFunctions03/Blends/Blend_Lighten`
> 目录 `Engine_MaterialFunctions03/Blends` · 2 入 1 出 · 6 个内部节点
> 引擎描述：Returns the lighter of the two values for each pixel.
> 入选依据：目录 Blends 全收

---

## 1. 用途

逐像素取两者中更亮的。做高光叠加。

## 2. 输入引脚（实读）

「内部去向」由实读节点图算出：这个引脚进了内部哪个节点的哪个引脚，`×N` 是接了 N 处。引擎给引脚写了说明的会多一列「说明」。

| 引脚 | 类型 | 默认 | 内部去向 | 说明 |
|---|---|---|---|---|
| `Base` | Vector3 | — | `Custom`.In1 | Base texture input |
| `Blend` | Vector3 | — | `Custom`.In2 | Blend texture input |

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `Result` | `Custom` | Returns the lighter of the two values for each pixel. |

## 4. 内部结构

共 6 个节点：`FunctionInput` ×2、`TextureSample` ×2、`FunctionOutput` ×1、`Custom` ×1。

纹理采样节点 2 个。

全部连线（上游 → 下游.引脚）：

```
`Custom` → 输出 `Result`
`TextureSample#15` → 输入 `Base`.Preview
`TextureSample#16` → 输入 `Blend`.Preview
输入 `Base` → `Custom`.In1
输入 `Blend` → `Custom`.In2
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
