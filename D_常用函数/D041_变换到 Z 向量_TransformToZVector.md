# D041 · 变换到 Z 向量 TransformToZVector

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/TransformToZVector`
> 目录 `Engine_MaterialFunctions02/Math` · 3 入 1 出 · 10 个内部节点
> 引擎描述：This transforms a vector based on a Z vector and generated orthogonal X and Y vectors. Useful for transforming worldposition based on Hit normals etc.
> 入选依据：入度 2

---

## 1. 用途

按给定的 Z 向量重建一组基并变换，做定向投影。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Vector to Transform` | Vector3 | — | — |
| `Z Vector` | Vector3 | — | — |
| `Center Location` | Vector3 | — | Center Location will be subtracted from the Transformed Vector which is useful for centering the transformed vectors around something like ObjectPosition for example. Defaults to 0. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
