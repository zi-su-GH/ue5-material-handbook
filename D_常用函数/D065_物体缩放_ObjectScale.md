# D065 · 物体缩放 ObjectScale

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/V2/ObjectScale`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset/V2` · 0 入 4 出 · 15 个内部节点
> 引擎描述：Returns the object's XYZ scale together and seperately.This is not compatible with the pixel shader.
> 入选依据：入度 9

---

## 1. 用途

物体的 XYZ 缩放，整体和分量各一份。按缩放做补偿计算时用。

## 2. 输入引脚（实读）

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Scale XYZ` | Returns a float3 value that is equal to the objects XYZ scale. This is not compatible with the pixel shader. |
| `Scale X` | Returns a scalar value that is equal to the object's X-scale. This is not compatible with the pixel shader. |
| `Scale Y` | Returns a scalar value that is equal to the object's Y-scale. This is not compatible with the pixel shader. |
| `Scale Z` | Returns a scalar value that is equal to the object's Z-scale. This is not compatible with the pixel shader. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
