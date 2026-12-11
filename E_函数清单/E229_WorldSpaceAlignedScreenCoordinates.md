# E229 · WorldSpaceAlignedScreenCoordinates

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/UVs/WorldSpaceAlignedScreenCoordinates`
> 目录 `Engine_MaterialFunctions02/UVs` · 1 入 2 出 · 21 个内部节点
> 菜单可见：true

## 1. 用途

Moves the center of screen aligned coordinates to the center of a world position. A second output scales the results based on the users fov and view size to maintain a consistent look across multiple resolutions.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Center Point World Position` | Vector3 | — | Defaults to the component's pivot point. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Offset UVs` | Float（任意） | — |
| `Offset and Scaled UVS` | Float（任意） | This output is scaled based on the camera's fov and the view size. Which will produce more predictable results. For most use cases, this value should be multiplied by a large number. |

## 4. 内部构成

内部节点 21 个；调用了 `BreakOutFloat2Components`、`ComponentPivotLocation`、`FOV`、`ScreenResolution`、`TransformToClipSpace`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
