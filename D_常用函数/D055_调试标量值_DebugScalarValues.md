# D055 · 调试标量值 DebugScalarValues

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/DebugScalarValues`
> 目录 `Engine_MaterialFunctions02/Utility` · 4 入 1 出 · 127 个内部节点
> 引擎描述：Enter a value into the material function and read its return value as a number in uv space.
> 入选依据：入度 4

---

## 1. 用途

把一个标量接到函数上，用参数查看中间结果。调试用。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Number` | Scalar | — | — |
| `MaximumNumberOfDigits` | Scalar | — | Max number of displayed integers. |
| `UVs` | Vector2 | — | — |
| `DebugTextLocation RG_UpperRight BA_LowerLeft` | Vector4 | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
