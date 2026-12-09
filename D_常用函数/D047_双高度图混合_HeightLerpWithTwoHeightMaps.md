# D047 · 双高度图混合 HeightLerpWithTwoHeightMaps

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/HeightLerpWithTwoHeightMaps`
> 目录 `Engine_MaterialFunctions02/Texturing` · 6 入 4 出 · 22 个内部节点
> 引擎描述：Lerp between two values or textures based off of two height map and a transition value.
> 入选依据：入度 2

---

## 1. 用途

两张高度图各管一边，按高度差混合。比单高度图版过渡更自然。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Diffuse 1` | Vector3 | — | Enter a color or texture. This texture Acts as the base. |
| `Diffuse 2` | Vector3 | — | Enter a color or texture. This texture is exposed as the Transistion Phase increases. |
| `Transistion Phase` | Scalar | — | Enter a value between 0-1. |
| `Height Texture 1` | Scalar | — | Enter a grayscale heightmap with values between 0-1. |
| `Height Texture 2` | Scalar | — | Enter a grayscale heightmap with values between 0-1. |
| `Contrast` | Scalar | — | Uses cheap contrast function and adds one instruction. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Results` | Lerped result of value a and b based off of the input heightmap and transition value. |
| `Alpha` | Value used in lerp function. Positive 1 lerps to texture 1 |
| `Lerp Alpha No Contrast` | Value used in lerp function. Positive 1 lerps to texture 1. |
| `Resulting Height Map` | Value used in lerp function. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
