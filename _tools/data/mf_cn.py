# -*- coding: utf-8 -*-
"""D 系列材质函数的中文名与用途句。中文名不含空格（文件名要求）。"""

CN = {'BellCurve': ('钟形曲线', '输出正态分布形状的曲线，中心 1、两端趋 0。做柔和的光斑、圆形衰减、概率分布遮罩。两个输出分别是曲线本身和它的反相。'),
 'BoxMask-2D': ('二维方框遮罩', '在 UV 空间画一个可调大小与羽化的矩形。做方形光斑、界面高亮框、方形渐变。'),
 'BoxMask-3D': ('三维方框遮罩', '三维空间的方框，按距离场算衰减。做盒状体积光、立方体发光体。'),
 'DiamondGradient': ('菱形渐变', 'UV0 上的菱形渐变。四个角是 1，中心到边中点线性下降。做菱形光斑、装饰图案。'),
 'GeneratedRoundRect': ('程序化圆角矩形', '在 UV 空间画一个带圆角的矩形，尺寸与圆角可调。UI 图标底板、圆角高亮框。'),
 'LinearGradient': ('线性渐变', 'UV0 上沿 U 或 V 的 0–1 线性渐变。两者都是 `ComponentMask` 的封装，做遮罩最省事的起点。'),
 'RadialGradient': ('径向渐变', 'UV0 上从中心往外线性衰减的圆形渐变。和指数版相比衰减更平缓。'),
 'RadialGradientExponential': ('指数径向渐变', '从中心往外衰减的圆形渐变，`Density` 控制衰减曲线。默认值 2.333 让边缘偏硬。'),
 'SphereGradient-2D': ('二维球面渐变', 'UV 空间里模拟球面深度：中心最亮、边缘按球面法线衰减。做圆形物体的假体积感，三个输出是不同通道组合。'),
 'SphereGradient-3D': ('三维球面渐变', '按三维向量算球面深度，用于世界空间的球体。做球形光源、护盾的球面衰减。'),
 'BlurSampleOffsets': ('模糊采样偏移', '一次输出多个 2D 偏移向量，给模糊采样用。8 个输出对应 8 个方向的采样点，省掉手接一堆 `Add`。'),
 'CheapContrast': ('廉价对比度', '10 个节点实现的对比度调整，`Contrast` 默认 0 表示不变。D001/D002 内部用它算投影权重。'),
 'SCurve': ('S曲线', '把线性值映射成 S 形曲线，暗部更暗、亮部更亮、中间过渡平滑。调色和遮罩柔化都用。'),
 'sRGBToLinear': ('sRGB转线性', '把 sRGB 编码的颜色值转成线性空间。手动控制颜色空间时用，正常贴图靠采样器类型自动处理。'),
 'AlphaOffset': ('Alpha偏移', '给 Alpha 加一个偏移同时保持 0–1 范围。调整透明度的整体基准。'),
 'CameraDepthFade': ('相机深度淡出', '按到相机的距离做淡出：贴近相机时 0，远了变白。防止相机穿模时看到物体内部。'),
 'Spherical-Cap-Intersection': ('球冠相交', '算两个球冠相交区域的面积，用于体积光照的球体相交。两个输出分别是相交面积与遮罩。'),
 'ComputeMipLevel': ('计算Mip级别', '按 UV 的屏幕导数算当前像素的 mip 级别，输出标量。手动控制采样精度时用。引擎这条没有描述。'),
 'DetailTexturing': ('细节纹理', '在基础色和法线上叠一层高频细节，近看有颗粒、远看随 mipmap 消失。引擎无描述，按引脚实现。'),
 'FlattenNormal': ('压平法线', '`Lerp(Normal, (0,0,1), Flatness)`，5 个节点。材质融合时衰减法线强度。'),
 'ParallaxOcclusionMapping': ('视差遮蔽映射', '射线步进伪造真实凹凸与自阴影，127 个节点。引擎警告其开销不能用指令数估算。'),
 'ScaleUVsByCenter': ('按中心缩放UV', '以 UV 中心为锚点缩放，不影响其他区域的采样。做局部放大、径向缩放动画。'),
 'TextureCropping': ('纹理裁剪', '按 UV 范围裁一块贴图出来，引擎注明「适合做自发光」。图集取图、序列帧动画。'),
 'TriplanarCameraVector': ('三平面相机向量', '用一张 2D 贴图伪造天空盒六面。背景天空、廉价环境反射。'),
 'WorldAlignedNormal': ('世界对齐法线', '法线贴图的世界对齐版，72 个节点，比贴图版重一倍。不规则模型要细节又没 UV 时用。'),
 'WorldAlignedTexture': ('世界对齐纹理', '按世界坐标铺贴图，物体转动贴图不动。三平面映射的封装，三次采样。'),
 'FixRotateAboutAxisNormals': ('修正绕轴旋转法线', '配合 `RotateAboutAxis` 使用，修正顶点旋转后法线没有跟着转的问题。'),
 'SafeNormalize': ('安全归一化', '长度为零时返回 0 而不是 NaN。任何可能拿到零向量的归一化都该用它。'),
 'ScreenResolution': ('屏幕分辨率', '输出当前可见分辨率与渲染分辨率。UI 对齐、屏幕空间效果的基础。'),
 'SplitComponents': ('拆分分量', '把一个向量拆成四个标量输出。比 `ComponentMask` 少接几次。引擎无描述。'),
 'TangentBasis': ('切线基', '输出世界空间的切线、副切线、法线三个向量。自定义光照、法线重算。'),
 'AddComponents': ('分量求和', '把二/三/四通道的所有分量加起来输出单值。做亮度近似、通道合并。'),
 'CreateThirdOrthogonalVector': ('求第三正交向量', '给两个向量算出与它们都垂直的第三个，构成正交基。法线空间重建。'),
 'InverseTransformMatrix': ('逆变换矩阵', '把向量从某个基变换回原基。与 `Transform3x3Matrix` 成对使用。'),
 'MakeVectorsOrthogonal': ('向量正交化', '用叉积把一组向量修正成互相垂直。法线空间、切线空间重建。'),
 'Pi': ('圆周率倍数', '输出 π 乘输入值。角度与弧度换算、周期性函数。'),
 'TimeWithSpeedVariable': ('可变速时间', '时间乘速度，可选回绕。`Time` 节点的加强版，长跑项目必须用它避免精度下降。'),
 'Transform3x3Matrix': ('三阶矩阵变换', '把向量从一个基变换到另一个基，19 次被其他函数调用，是整库里最基础的工具之一。'),
 'TransformToClipSpace': ('变换到裁剪空间', '把世界位置转到裁剪空间（渲染目标坐标）。屏幕空间效果、投影计算。'),
 'TransformToZVector': ('变换到Z向量', '按给定的 Z 向量重建一组基并变换，做定向投影。'),
 'ms_PivotPainter2_Decode8BitAlphaAxisExtent': ('解码8位轴范围', 'Pivot Painter 2 的配套解码：把 8 位贴图数据还原成轴范围信息。'),
 'ms_PivotPainter2_DecodeAxisVector': ('解码轴向量', 'Pivot Painter 2 配套：把局部空间向量解码回世界空间。'),
 'ms_PivotPainter2_DecodePostion': ('解码位置', 'Pivot Painter 2 配套：把局部空间位置解码回世界空间。'),
 'ms_PivotPainter2_ReturnParentTextureInfo': ('读父级贴图信息', 'Pivot Painter 2 配套：读取子物体父级的贴图数据，做层级式风摆。'),
 'HeightLerp': ('按高度混合', '按高度图的值在两种颜色/贴图之间过渡，带过渡宽度控制。地形层混合的核心。'),
 'HeightLerpWithTwoHeightMaps': ('双高度图混合', '两张高度图各管一边，按高度差混合。比单高度图版过渡更自然。'),
 'WorldPositionWithScale': ('带缩放的世界位置', '世界位置除以一个数再拆成多个输出。世界坐标驱动的贴图缩放。'),
 'WorldPositionBehindTranslucency': ('半透明后世界位置', '重建半透明物体背后的世界位置，做「透过玻璃看到的场景」这类效果。'),
 'AppendMany': ('批量拼接', '一次把最多四个标量拼成一个向量，省掉串接多个 `AppendVector`。'),
 'BlendAngleCorrectedNormals': ('角度校正法线混合', '混合两张法线贴图并校正方向，避免简单相加导致的法线偏斜。做贴花叠在表面上。'),
 'CameraDirectionVector': ('相机方向', '世界空间的相机朝向。与视线相关的所有效果都要它。'),
 'CameraVectorWithWPOOptions': ('相机向量（带位移选项）', '取相机向量，可选是否计入顶点位移。开了 WPO 的物体需要对应选项才准。'),
 'DebugFloat3Values': ('调试三通道值', '把向量接到函数上，通过参数实时查看各分量。调试用。'),
 'DebugScalarValues': ('调试标量值', '把一个标量接到函数上，用参数查看中间结果。调试用。'),
 'DitherTemporalAA': ('时域抖动', '屏幕空间 + 时间维度的抖动图案，做半透明抖动（TAA 下平滑）代替真透明。'),
 'FOV': ('视场角', '输出当前相机的 FOV 相关值。投影计算、屏幕空间换算。'),
 'LinearSine': ('线性正弦', '在 0–1 区间线性过渡、但形状接近正弦的曲线。比真 `Sine` 好控制。'),
 'Swizzle': ('通道重排', '按参数任意重排通道顺序。比 `ComponentMask` 灵活。引擎无描述。'),
 'VectorLength': ('向量长度', '输出向量的长度，14 次被其他函数调用。距离计算的基础件。'),
 'VectorToRadialValue': ('向量转径向值', '把坐标或向量转成径向的角度与距离。做极坐标效果、雷达图。'),
 'ComponentPivotLocation': ('组件枢轴位置', '输出组件原点的世界位置。与物体枢轴点不同，组件有自己的变换。'),
 'ObjectPivotPoint': ('物体枢轴点', '物体枢轴的世界位置，两个输出分别是位置和是否有效的标记。'),
 'ObjectScale': ('物体缩放', '物体的 XYZ 缩放，整体和分量各一份。按缩放做补偿计算时用。'),
 'Wind': ('风', '输出风力强度、速度等四个分量，SpeedTree 与植被风摆的接口。'),
 'Blend_ColorBurn': ('颜色加深', '混合图越暗，结果颜色越浓。提亮暗部的同时保住基础色。'),
 'Blend_ColorDodge': ('颜色减淡', '用反转的混合图除基础色。强提亮，容易过曝。'),
 'Blend_Darken': ('变暗', '逐像素取两者中更暗的。做阴影叠加、压暗。'),
 'Blend_Difference': ('差值', '两者相减取绝对值。做检测、反相类效果。'),
 'Blend_Exclusion': ('排除', '类似差值但对比更弱，中点偏灰。温和的反相混合。'),
 'Blend_HardLight': ('强光', 'Overlay 的强化版，对比更狠。'),
 'Blend_Lighten': ('变亮', '逐像素取两者中更亮的。做高光叠加。'),
 'Blend_LinearBurn': ('线性加深', '两值相加后减 1。整体压暗但保留细节。'),
 'Blend_LinearDodge': ('线性减淡', '两值直接相加。提亮，超过 1 就过曝。'),
 'Blend_LinearLight': ('线性光', 'Overlay 的线性版本，结果偏硬。'),
 'Blend_Overlay': ('叠加', '对齐 Photoshop 的叠加模式：亮的更亮、暗的更暗，对比拉大。'),
 'Blend_PinLight': ('点光', 'Overlay 的柔化版，用纯白或纯黑当混合图时退化成常规叠加。'),
 'Blend_Screen': ('滤色', '两者反相相乘再反相。只提亮不压暗，做光晕、玻璃反光。'),
 'Blend_SoftLight': ('柔光', 'Overlay 的柔和版，对比变化温和。做微妙的光影调整。'),
 'Lerp_ScratchGrime': ('刮痕与污渍混合', '材质层专用的混合：叠上划痕和污渍，带高度与对比度控制。'),
 'Lerp_ScratchGrime2': ('刮痕与污渍混合2', '同上的第二版，参数与过渡略有差别。'),
 'MF_TransmittanceToMeanFreePath': ('透射率转平均自由程', '把消光系数换算成次表面散射的平均自由程。Substrate 分层着色用。'),
 'Substrate-IOR-To-F0': ('IOR转F0', '把电介质的折射率换算成 F0 反射率。Substrate 里配 BSDF 用。'),
 'ms_PivotPainter2_UnpackIntegerAsFloat': ('解码整数为浮点', 'Pivot Painter 2 配套：把打包进整数的浮点数据还原出来，读贴图里存的枢轴与方向信息。'),
 'HueShift': ('色相偏移',
              '绕灰轴旋转 RGB 向量来偏移色相，百分比 0–1 对应色相环一整圈。9 个节点，保亮度但值域会越界。',
              '### 它到底做什么\n'
              '\n'
              '不是 HSV 空间里转色相，是把 RGB 当三维向量、绕灰轴 `(1,1,1)/√3` 旋转。旋转轴就是灰度方向，所以灰色输入原样输出，红绿蓝互相转。9 个内部节点的实读连线：\n'
              '\n'
              '```\n'
              'Texture ────────────────→ RotateAboutAxis.Position\n'
              'Texture ────────────────→ Add.B\n'
              'Constant3Vector(1,1,1) ─→ Normalize ─→ RotateAboutAxis.NormalizedRotationAxis\n'
              'Hue Shift Percentage ───→ RotateAboutAxis.RotationAngle\n'
              'Constant(0) ────────────→ RotateAboutAxis.PivotPoint\n'
              'RotateAboutAxis ────────→ Add.A\n'
              'Add ────────────────────→ FunctionOutput.Result\n'
              'Constant3Vector(0,1,0) ─→ FunctionInput(Texture).Preview（只喂预览色，不参与计算）\n'
              '```\n'
              '\n'
              '### 角度怎么算\n'
              '\n'
              '`RotateAboutAxis` 的 `Period` 属性实读为 `1.0`，编译期代码是 `Angle = RotationAngle × 2π / '
              'Period`（`MaterialExpressions.cpp` 的 '
              '`UMaterialExpressionRotateAboutAxis::Compile`）。所以百分比直接对应色相环的圈数：\n'
              '\n'
              '| 百分比 | 角度 | 纯红 (1,0,0) 的结果 |\n'
              '|---|---|---|\n'
              '| 0.0833 | 30° | (0.911, 0.333, −0.244) |\n'
              '| 0.25 | 90° | (0.333, 0.911, −0.244) |\n'
              '| 0.3333 | 120° | (0, 1, 0) 纯绿 |\n'
              '| 0.6667 | 240° | (0, 0, 1) 纯蓝 |\n'
              '| 1.0 | 360° | 回到纯红 |\n'
              '\n'
              '数字用 Rodrigues 公式手算，与源码的角度映射一致。把 `Period` 设成 3，则 1.0 只转 120°。\n'
              '\n'
              '### RotateAboutAxis 后面为什么还要 Add 原色\n'
              '\n'
              '`RotateAboutAxis` 的 HLSL 返回的是**偏移量**不是旋转后的位置（`MaterialTemplate.ush` 结尾 `return R - '
              'UAxis;`）。`Add` 那一步把偏移加回原位置，得到的才是旋转后的颜色。拆掉它会拿到「新色 − 原色」的差值，一半是负数。\n'
              '\n'
              '### 值域会越界，这是它最大的问题\n'
              '\n'
              '旋转保持 RGB 三通道之和不变（绕灰轴转的性质），但单个通道会跑出 0–1。上表里 30° 就有负通道，50%（180°）时 R 是 '
              '−0.333。负值在材质输出阶段被截断，饱和度高的纯色在中段会掉通道、偏色，不是平滑转色相。\n'
              '\n'
              '要值域安全的色相偏移，用 `RgbToHsv` → 改 H → `HsvToRgb` 自己接，那两个节点都在菜单里（MCP 实测可添加）。本函数胜在便宜（9 '
              '个节点）和保亮度，适合调色板轮换、假色、HUD 微调，不适合大面积纹理的整体调色。')}
