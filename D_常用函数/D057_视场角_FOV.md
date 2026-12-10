# D057 · 视场角 FOV

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Utility/FOV`
> 目录 `Engine_MaterialFunctions02/Utility` · 0 入 3 出 · 10 个内部节点
> 引擎描述：Returns the current cameras FOV setting
> 入选依据：入度 2

---

## 1. 用途

输出当前相机的 FOV 相关值。投影计算、屏幕空间换算。

## 2. 输入引脚（实读）

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 来源 | 说明 |
|---|---|---|
| `FOV ` | `ComponentMask#23` | Returns the fov before expensive conversions are run. |
| `FOV in radians` | `ComponentMask#22` | — |
| `FOV angle in degrees` | `ComponentMask#19` | — |

## 4. 内部结构

共 10 个节点：`FunctionOutput` ×3、`Custom` ×3、`ComponentMask` ×3、`Multiply` ×1。

全部连线（上游 → 下游.引脚）：

```
`ComponentMask#19` → 输出 `FOV angle in degrees`
`Custom#28` → `Multiply`.A
`Multiply` → `ComponentMask#19`
`ComponentMask#22` → 输出 `FOV in radians`
`Custom#28` → `ComponentMask#22`
`ComponentMask#23` → 输出 `FOV `
`Custom#26` → `ComponentMask#23`
```

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 链路与去向由实读节点图生成*
