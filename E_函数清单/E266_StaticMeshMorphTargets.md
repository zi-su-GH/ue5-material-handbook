# E266 · StaticMeshMorphTargets

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/WorldPositionOffset/StaticMeshMorphTargets`
> 目录 `Engine_MaterialFunctions02/WorldPositionOffset` · 0 入 5 出 · 23 个内部节点
> 菜单可见：true

## 1. 用途

Unpacks Morph Data From the 3ds Max Morph Packer Script

> 引擎写在函数资产上的原文，尚未翻译。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

无输入引脚。

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Morph Target 1 Normals` | Float（任意） | — |
| `---------------` | Scalar | Vector2 | Vector3 | Vector4 | Float（任意） | MaterialAttributes | Substrate | — |
| `Morph Target 1 WPO` | Float（任意） | — |
| `Morph Target 2 WPO` | Float（任意） | — |
| `Pivot Position WS` | Float（任意） | Returns the pivot point information for each element in world space if that option was chosen in the script at the time the model was processed. The output of this pin is in world space. |

## 4. 内部构成

内部节点 23 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（英文）*
