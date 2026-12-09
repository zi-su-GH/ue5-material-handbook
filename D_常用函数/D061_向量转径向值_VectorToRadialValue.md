# D061 · 向量转径向值 VectorToRadialValue

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/VectorToRadialValue`
> 目录 `Engine_MaterialFunctions02/Utility` · 2 入 3 出 · 28 个内部节点
> 引擎描述：The input coordinates or vector will be transformed into radial coordinates. In the case of a vector the angle will be output in one channel and the length of the vector in the other.
> 入选依据：入度 5

---

## 1. 用途

把坐标或向量转成径向的角度与距离。做极坐标效果、雷达图。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Swizzle Coordinate Output` | Static_Bool | — | Switch the order of the channels exported from the "radial coordinates" output. |
| `Vector or UVs` | Vector2 | — | Insert a vector 2 value to retrieve the vectors angle or insert uvs to retrieve radial coordinates. Note that (0,0) is not an acceptable number. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Radial Coordinates` | The input coordinates or vector will be transformed into radial coordinates. In the case of a vector the angle will be output in one channel and the length of the vector in the other. |
| `Vector Converted to Angle` | This will return the angle of of the input vector or a radial gradient in the case of input uvs. |
| `Linear Distance` | Returns the linear length of the input vector or a gradient of distances in the case of uvs. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
