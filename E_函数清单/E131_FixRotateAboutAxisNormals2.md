# E131 · FixRotateAboutAxisNormals2

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/FixRotateAboutAxisNormals2`
> 目录 `Engine_MaterialFunctions02` · 4 入 4 出 · 17 个内部节点
> 菜单可见：false

## 1. 用途

配合绕轴旋转的顶点着色器使用，让顶点法线跟着一起转。

> 引擎写在函数资产上的说明，实读；中文是译的。

`expose_to_library = false`，菜单里不出现，只能在别的函数内部调用。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Rotation Axis` | Vector3 | — | 用和旋转模型顶点时相同的旋转轴。 |
| `Rotation Angle` | Vector3 | — | 用和旋转模型顶点时相同的旋转角。 |
| `World Space Vertex Normals` | Vector3 | — | 默认由 VertexNormalWS 填充。 |
| `Movement Mask` | Scalar | — | 控制法线形变量，可以当遮罩用。 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `New Tangent Space Vertex Normal` | Float（任意） | 建议在 custom uvs 输入里算好。输出接到 BlendAngleCorrectedNormals 的 BaseNormal，你的法线图接 AdditionalNormal，结果进材质的法线输入。 |
| `New Tangent Space Vertex Normal RG` | Float（任意） | 建议在 custom uvs 输入里算好，输出结果接到后续节点对应的输入。 |
| `New Tangent Space Vertex Normal B` | Float（任意） | 建议在 custom uvs 输入里算好，输出结果接到后续节点对应的输入。 |
| `New World Space Vertex Normal` | Float（任意） | 建议在 custom uvs 输入里算好，输出结果接到后续节点对应的输入。 |

## 4. 内部构成

内部节点 17 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 引擎原文（中译）*
