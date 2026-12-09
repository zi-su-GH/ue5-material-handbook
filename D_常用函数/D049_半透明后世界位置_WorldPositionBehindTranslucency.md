# D049 · 半透明后世界位置 WorldPositionBehindTranslucency

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/UVs/WorldPositionBehindTranslucency`
> 目录 `Engine_MaterialFunctions02/UVs` · 2 入 1 出 · 20 个内部节点
> 引擎描述：This will recreate the scenes world position behind a translucent surface.
> 入选依据：入度 2

---

## 1. 用途

重建半透明物体背后的世界位置，做「透过玻璃看到的场景」这类效果。

## 2. 输入引脚（实读）

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `SceneDepth` | Scalar | — | Allows overriding scene depth with custom sampling. |
| `Exclude WPO Offsets` | Static_Bool | — | False by default. |

## 3. 输出引脚（实读）

| 引脚 | 说明 |
|---|---|
| `Result` | — |

## 4. 备注

说明列为空表示引擎没有填那条引脚说明，不是抓漏。配法与坑待补。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 配法与坑待补*
