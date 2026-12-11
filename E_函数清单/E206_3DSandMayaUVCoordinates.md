# E206 · 3DSandMayaUVCoordinates

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/3DSandMayaUVCoordinates`
> 目录 `Engine_MaterialFunctions02/Texturing` · 0 入 4 出 · 24 个内部节点
> 菜单可见：true

## 1. 用途

Inverts the green channel in each set of model uvs to place 0,0 in the bottom left hand corner to match 3D Studio Max and Mayas UV layouts. Flipping the values are important if you're storing specific values in the uv channels.

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `UVChannel0` | Float（任意） | Unreal channel 0, Max channel 1 |
| `UVChannel1` | Float（任意） | Unreal channel 1, Max channel 2 |
| `UVChannel2` | Float（任意） | Unreal channel 2, Max channel 3 |
| `UVChannel3` | Float（任意） | Unreal channel 3, Max channel 4 |

## 4. 内部构成

内部节点 24 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
