# D063 · 物体枢轴点 ObjectPivotPoint

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/ObjectPivotPoint`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 0 入 2 出 · 5 个内部节点
> 引擎描述：Returns the object's pivot point in world space. This is not compatible with the pixel shader.
> 入选依据：入度 2

---

## 1. 用途

物体枢轴的世界位置，两个输出分别是位置和是否有效的标记。

## 2. 输入引脚（实读）

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Object Pivot Location` | Returns the object's pivot point in world space. This only works with the vertex shader. |
| `Mesh Particle Pivot Location` | Returns the object's pivot point in world space. This only works with the vertex shader. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
