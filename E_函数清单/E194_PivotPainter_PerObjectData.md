# E194 · PivotPainter_PerObjectData

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/PivotPainter/PivotPainter_PerObjectData`
> 目录 `Engine_MaterialFunctions02/PivotPainter` · 0 入 6 出 · 30 个内部节点
> 菜单可见：true

## 1. 用途

Processes and organizes world position and angle information stored in the model's uvs by the Pivot Painter MAXScript.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `X-Axis Vector` | Float（任意） | Returns a normalized vector pointing down the elements X-Axis. Which points from the pivot point toward the averaged center of the mesh. |
| `Pivot Position` | Float（任意） | Returns the pivot point information for each element in world space. |
| `Random Value Per Element` | Float（任意） | Returns a random value per element in the 0-1 range. |
| `Custom Alpha Values` | Float（任意） | Returns the custom falloff values stored in the vertex alpha channel of the model. |
| `Object Scale` | Float（任意） | Returns a scalar value that is equal to the objects uniform scale. |
| `Black Mask` | Unknown | Returns a black value for surfaces that are painted black by the pivot painter tool. This mask only works in the vertex shader. |

## 4. 内部构成

内部节点 30 个；调用了 `ObjectScale`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
