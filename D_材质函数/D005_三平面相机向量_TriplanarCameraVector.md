# D005 · 三平面相机向量 TriplanarCameraVector

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Texturing/TriplanarCameraVector.uasset`
> 目录 `Engine_MaterialFunctions01/Texturing` · 5 入 1 出 · 26 个内部节点
> 一句话：用一张 2D 贴图伪造天空盒，六个方向都能用，省一张立方体贴图。
> 引擎描述：Applies a texture to the background, similar to a cubemap but uses the same 2d texture for all sides

---

## 1. 用途

按视线方向在三轴上投影一张 2D 贴图，模拟天空盒。

引擎描述说得很直白：`similar to a cubemap but uses the same 2d texture for all sides`——用一张图代替六面立方体贴图，省内存也省制作成本。

做背景天空、远景环境球、程序化云层。`AxisFadeContrast` 默认 16 就是为了把六个面之间的接缝糊掉。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Texture` | Texture2D | 无 | 要铺的 2D 贴图 |
| `Tiling` | Vector3 | (1, 1, 1) | 三个方向的平铺倍数 |
| `Offset` | Vector3 | (0, 0, 0) | 三个方向的偏移 |
| `CameraVector` | Vector3 | (0, 0, 0) | 视线方向，通常接 `CameraVectorWS` |
| `AxisFadeContrast` | Scalar | 16 | 六个面之间的接缝淡化强度 |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Result` | Vector3 | — | 按视线方向采样的结果 |

## 4. 常用配法

**配法一：天空球。** 挂在一个大球体的材质上，`CameraVector` 接 `CameraVectorWS`，`Result` 接 Emissive。球体不用真的很大，反向法线也行。

**配法二：环境反射的假象。** 用一张环境图，按反射向量采样，做廉价的假反射。把 `CameraVector` 换成 `ReflectionVectorWS`。

**配法三：调接缝。** `AxisFadeContrast` 默认 16 已经比较硬，觉得接缝明显就降到 4–8；觉得糊成一片就调高。

**配法四：多层视差。** 两层不同 `Tiling` 和 `Offset` 的采样相加，做云层的厚度感。

## 5. 坑与自检

### 5.1 坑

**接缝是必然的。** 三平面投影在轴交界处一定有缝，`AxisFadeContrast` 只是把缝糊掉，不是消除。贴图本身最好是无缝的。

**它不做视差，是「贴上去」的。** 相机移动时云层不会有真实的远近变化。要视差得自己叠多层。

**`CameraVector` 接错会整片糊。** 必须接世界空间的视线方向（`CameraVectorWS`），接成切线空间的结果会随物体旋转。

**只在背景用。** 它是给天空球这类「无限远」物体设计的，贴到近处物体上比例会明显不对。

### 5.2 自检 3 问

1. `CameraVector` 接的是世界空间方向吗？
2. 贴图是无缝的吗？接缝糊不掉只能靠贴图本身。
3. 这个物体是背景还是近景？近景不该用。

## 6. 附录 · 元数据

| 项 | 值 |
|---|---|
| 路径 | `/Engine/Functions/Engine_MaterialFunctions01/Texturing/TriplanarCameraVector.uasset` |
| 目录 | `Engine_MaterialFunctions01/Texturing` |
| 内部节点数 | 26 |
| 输入 / 输出 | 5 / 1 |
| 可信度 | 引脚、默认值、节点数、引擎描述 = `get_material_info` 实读；配法与坑 = 经验判断 |

---

*D 系列手写 · 数据实读于 UE 5.8.4*
