# D046 · 按高度混合 HeightLerp

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/HeightLerp`
> 目录 `Engine_MaterialFunctions02/Texturing` · 5 入 3 出 · 18 个内部节点
> 引擎描述：Lerp between two values or textures based off of a height map and a transition value.
> 入选依据：入度 3

---

## 1. 用途

按高度图的值在两种颜色/贴图之间过渡，带过渡宽度控制。地形层混合的核心。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `A` | Vector3 | — | Enter a color or texture. This texture Acts as the base. |
| `B` | Vector3 | — | Enter a color or texture. This texture is exposed as the Transistion Phase increases. |
| `Transition Phase` | Scalar | — | Enter a value between 0-1. |
| `Height Texture` | Scalar | — | Enter a grayscale heightmap with values between 0-1. |
| `Contrast` | Scalar | — | Uses cheap contrast function and adds one instruction. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Results` | Lerped result of value a and b based off of the input heightmap and transition value. |
| `Alpha` | Value used in lerp function. |
| `Lerp Alpha No Contrast` | Value used in lerp function. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
