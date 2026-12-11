# E207 · 3dParticleOpacity

> 路径 `/Engine/Functions/Engine_MaterialFunctions02/Texturing/3dParticleOpacity`
> 目录 `Engine_MaterialFunctions02/Texturing` · 11 入 2 出 · 49 个内部节点
> 菜单可见：true

## 1. 用途

引擎没给这个函数写描述。能确认的是：它接收 11 个输入（`Depth Texture`、`Use dynamic (True) or explicit texture depth settings (False)`、`Dynamic Texture Depth Ratio`、`Explicit Texture Depth (WS)`、`Depth Texture Falloff Softness (WS) (1/n)`、`Use Near Camera Falloff` 等），输出 2 个（`Opacity`、`World Position Offset - Camera Offset`），内部 49 个节点。没有别的 Engine 函数调用它，是给材质直接用的入口。用途要看调用它的材质，这里不猜。

这个函数在材质函数菜单里可以直接拖出。

## 2. 输入引脚（实读）

「说明」列是引擎写的原文，没写的直接省掉，不编。引脚名、类型、默认值都实读。

| 引脚 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `Depth Texture` | Scalar | — | Add an inverted z-depth render (black near the camera and white values in the background). Be sure that the textures SRGB switch is disabled in the texture properties window. |
| `Use dynamic (True) or explicit texture depth settings (False)` | Static_Bool | — | The default setting is dynamic texture depth. Using explicit texture settings will allow you to specifiy exactly how many world units your depth texture represents. For example 512 units would make the texture 512 units deep. The dynamic texture depth option will use the ratio between the particles size and it's depth to scale the depth for differently scaled particles. For example if your ratio was set to 1, a square particle that was 512 units would set the 512 unit depth texture. A ratio value of .5 would generate a texture depth of 256. This helps the effect scale properly with various particle sizes. |
| `Dynamic Texture Depth Ratio` | Scalar | — | Enter the ratio of the height textures depth to the height textures width (use 3ds max world unit measurements). For instance, if you create a plane in a 3D application that is 512x512 and you render a height texture from that plane that represents 256 units away from the plane then you would calculate this number by dividing 256/512 which would be a ratio of .5. |
| `Explicit Texture Depth (WS)` | Scalar | — | World space scale of the depth texture. A value of 256 will make the depth texture 256 units deep. |
| `Depth Texture Falloff Softness (WS) (1/n)` | Scalar | — | The distance in world space units that the objects opacity gradually fades out across. Enter 1 divided by the number of world space units you would like the transition to take place across. For instance enter 1/16 in the input field and Unreal will convert that to 0.062500. Doing this ahead of time removes an instruction from the effect. |
| `Use Near Camera Falloff` | Static_Bool | — | Makes the object falloff as they approach the camera. The default value is false. |
| `Near Camera Falloff Start Distance` | Scalar | — | The distance in world space units from the camera where the object remains transparent. |
| `Near Camera Fade Distance (1/n)` | Scalar | — | The distance from the camera where the opacity fades to 0. Enter the reciprocal of the target distance. For example to fade the particle out over 256 units enter 1/256 which Unreal will turn into 0.003906. |
| `Use Depth In Camera Falloff Calculation` | Static_Bool | — | Makes closer pixels (according to the depth map) fade out before farther pixels. The default value is false. |
| `Use Particle Alpha` | Static_Bool | — | Multiplies the result by the particle color alpha channel. The default value is false. |
| `Camera Offset` | Scalar | — | This value should be the same value as "Texture Depth." The "Texture Depth" value is used as this inputs default value. |

## 3. 输出引脚（实读）

| 引脚 | 类型 | 说明 |
|---|---|---|
| `Opacity` | Float（任意） | — |
| `World Position Offset - Camera Offset` | Float（任意） | Emulates what camera offset does in the particle editor. |

## 4. 内部构成

内部节点 49 个；没有调用其它函数。

---

*引脚、默认值、描述、节点数实读于 UE 5.8.4 · 按结构陈述*
