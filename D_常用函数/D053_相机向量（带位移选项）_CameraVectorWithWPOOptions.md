# D053 · 相机向量（带位移选项） CameraVectorWithWPOOptions

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/CameraVectorWithWPOOptions`
> 目录 `Engine_MaterialFunctions02/Utility` · 1 入 1 出 · 10 个内部节点
> 引擎描述：Retrieves the camera vector with or without vertex shader offsets.
> 入选依据：入度 2

---

## 1. 用途

取相机向量，可选是否计入顶点位移。开了 WPO 的物体需要对应选项才准。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Use World Position Offsets` | Static_Bool | — | Defaults to true |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
