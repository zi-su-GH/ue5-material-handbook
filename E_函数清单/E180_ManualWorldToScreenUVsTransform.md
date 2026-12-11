# E180 · ManualWorldToScreenUVsTransform

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Math/ManualWorldToScreenUVsTransform`
> 目录 `Engine_MaterialFunctions02/Math` · 5 入 1 出 · 44 个内部节点
> 菜单可见：true

## 1. 用途

This function will allow one to manually recreate any perspective viewport without the use of any intrinsic view properties. This is helpful for Render to texture passes.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Camera Relative Position` | Vector3 | — | This will typically be world position - camera position. |
| `X Camera to World Vector` | Vector3 | — | 1,0,0 transformed from camera space to world space. |
| `Y Camera to World Vector` | Vector3 | — | 0,1,0 transformed from camera space to world space. |
| `Z Camera to World Vector` | Vector3 | — | 0,0,1 transformed from camera space to world space. |
| `Tan(FOV/2)*[1,Screen Res Y/X]` | Vector2 | — | Tan of FOV/2 for x. For y it's the ratio of the screen's y resolution to the x resolution multiplied by tan of fov/2. See an example within this function. |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `Screen UVs` | Float（任意） |

## 4. 内部构成

内部节点 44 个；调用了 `BreakOutFloat2Components`、`FOV`、`ScreenResolution`。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
