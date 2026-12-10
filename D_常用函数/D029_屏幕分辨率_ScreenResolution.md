# D029 · 屏幕分辨率 ScreenResolution

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/ScreenResolution`
> 目录 `Engine_MaterialFunctions02` · 0 入 2 出 · 4 个内部节点
> 引擎描述：Retrieves the visible screen resolution and the render target size.
> 入选依据：入度 3

---

## 1. 用途

输出当前可见分辨率与渲染分辨率。UI 对齐、屏幕空间效果的基础。

## 2. 输入引脚（实读）

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 来源 |
|---|---|
| `Visible Resolution` | `ViewSize` |
| `Buffer Resolution` | `ViewProperty` |

## 4. 内部结构

共 4 个节点：`FunctionOutput` ×2、`ViewSize` ×1、`ViewProperty` ×1。

全部连线（上游 → 下游.引脚）：

```
`ViewSize` → 输出 `Visible Resolution`
`ViewProperty` → 输出 `Buffer Resolution`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
