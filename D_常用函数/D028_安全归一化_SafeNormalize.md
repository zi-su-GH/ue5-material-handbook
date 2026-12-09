# D028 · 安全归一化 SafeNormalize

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/SafeNormalize`
> 目录 `Engine_MaterialFunctions02` · 2 入 2 出 · 14 个内部节点
> 引擎描述：If the input vectors length == 0 then return 0 else return the normalized vector by default. This avoids returning NAN or NULL. Optionally, one can pass in a default vector that should be used when the vector
> 入选依据：入度 10

---

## 1. 用途

长度为零时返回 0 而不是 NaN。任何可能拿到零向量的归一化都该用它。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Vector` | Vector3 | — | — |
| `Default` | Vector3 | — | Vector to be used when the normalized vector reaches 0 in length. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |
| `Length==0` | Returns 1 if the vector's length was 0. Otherwise, this output returns 0. |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
