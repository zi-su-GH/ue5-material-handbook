# E025 · WorldUnitsInPixel

> 路径 `/Engine/Functions/Engine_MaterialFunctions01/Coordinates/WorldUnitsInPixel`
> 目录 `Engine_MaterialFunctions01/Coordinates` · 2 入 1 出 · 11 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 2 个输入（`Depth`、`WorldUnits`），输出 1 个（`PIxels`），内部 11 个节点。它被 1 个函数调用：`ParticleDOF`。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Depth` | Scalar | — | from camera e.g. PixelDepth |
| `WorldUnits` | Scalar | — | — |

## 3. 输出引脚（实读）

| 引脚 | 类型 |
|---|---|
| `PIxels` | Float（任意） |

## 4. 内部构成

内部节点 11 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
