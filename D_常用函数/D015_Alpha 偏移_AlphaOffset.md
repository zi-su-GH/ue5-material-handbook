# D015 · Alpha 偏移 AlphaOffset

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Opacity/AlphaOffset`
> 目录 `Engine_MaterialFunctions01/Opacity` · 2 入 1 出 · 7 个内部节点
> 引擎描述：Applies an offset to alpha while keeping the range 0 to 1. Useful for blurred alphas that need to shrink.
> 入选依据：入度 3

---

## 1. 用途

给 Alpha 加一个偏移同时保持 0–1 范围。调整透明度的整体基准。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Alpha` | Scalar | — | — |
| `Offset` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
