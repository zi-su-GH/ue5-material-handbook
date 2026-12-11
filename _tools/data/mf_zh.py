# -*- coding: utf-8 -*-
"""引擎英文说明的中文对照。

key 是引擎原文（空白已规范化为单空格），value 是中文。
生成器查不到时回退英文原文，并在文档里标 [EN]，不静默丢。
"""

ZH = {'Transform a vector into a new basis': '把向量转换到一个新基（坐标系）下。',
 'Tiles a texture in worldspace': '在世界空间平铺贴图。',
 "Returns the object's XYZ scale together and seperately.This is not compatible with the pixel shader.": '返回物体的 XYZ '
                                                                                                         '缩放，合在一起和分开都有。不能在像素着色器里用。',
 'Draws a box in 2D Space. Controls for size and falloff.': '在二维空间画一个方框，尺寸和羽化可调。',
 'Generates a gradient representing the depth of a shere centered on the desired point.': '生成一个渐变，表示以指定点为中心的球体深度。',
 'Softer version of Overlay, solid white or black as blend will not result in solid color.': 'Overlay '
                                                                                             '的柔和版；混合色取纯白或纯黑时不会得到纯色。',
 'Use to creat Material layers that have scratches and grime': '用来做带划痕和污渍的材质层。',
 'Creates a gradient of 0 near the camera to white at Fade Length. Useful for preventing particles from camera clipping.0': '从相机附近的 '
                                                                                                                            '0 '
                                                                                                                            '渐变到 '
                                                                                                                            'Fade '
                                                                                                                            'Length '
                                                                                                                            '处的白，用来避免粒子被相机裁切。',
 'Crops a texture, useful for Emissives. Supply the top left and bottom right corners of the crop in 0-1 range.': '裁剪贴图，做自发光图集用。给出裁剪框的左上角和右下角，范围 '
                                                                                                                  '0–1。',
 'Enter a value into the material function and read its return value as a number in uv space.': '把一个值喂进函数，在 UV '
                                                                                                '空间里以数字形式读出它的返回值。',
 'Retrieves the visible screen resolution and the render target size.': '取可见屏幕分辨率和渲染目标尺寸。',
 'World space vector of the camera direction.': '相机朝向的世界空间向量。',
 'Returns a vectors length.': '返回向量长度。',
 'Allows you to quickly append up to 4 scalars in one function': '一个节点快速拼接最多 4 个标量。',
 'Uses UV Channel 0 to generate a linear gradient along the U or V axis': '用 UV0 沿 U 或 V 轴生成线性渐变。',
 'Cheaply adds contrast similar to pulling in edges in Photoshops Levels tool': '低成本加对比度，效果类似 Photoshop 色阶里把两端往里拉。',
 'If the input vectors length == 0 then return 0 else return the normalized vector by default. This avoids returning NAN or NULL. Optionally, one can pass in a default vector that should be used when the vector': '输入向量长度为 '
                                                                                                                                                                                                                     '0 '
                                                                                                                                                                                                                     '时返回 '
                                                                                                                                                                                                                     '0，否则返回归一化向量，避免出现 '
                                                                                                                                                                                                                     'NaN '
                                                                                                                                                                                                                     '或空值。也可以指定一个兜底向量。',
 'Returns the current cameras FOV setting': '返回当前相机的 FOV。',
 'Applies an S curve image adjustment': '施加 S 曲线图像调整。',
 'Inverts each texture, multiplies them together, then re-inverts the results.': '两张贴图各自取反、相乘、再取反。',
 'Returns the world position of the components origin.': '返回组件原点的世界坐标。',
 "Emulates Photoshop's overlay blend mode. Lighter pixels will become lighter, darker will become darker.": '模拟 '
                                                                                                            'Photoshop '
                                                                                                            '的叠加模式：亮的更亮，暗的更暗。',
 'Compute extinction coefficient and convert to mean free path according to OpenPBR spec. https://academysoftwarefoundation.github.io/OpenPBR/#model/dielectricbase/translucentbase': '按 '
                                                                                                                                                                                      'OpenPBR '
                                                                                                                                                                                      '规范算消光系数并转成平均自由程。',
 'Convert a dieletric IOR into a F0 value.': '把电介质的 IOR 转成 F0。',
 'Input a float 2, 3 or 4 and retrieve the sum of the component values.': '输入 float2/3/4，返回各分量之和。',
 'Corrects the normal direction of normal map that is overlayed on other normal maps. (Typically this would be a detail map.)': '修正叠加在其他法线图上的法线方向，通常用于细节法线图。',
 'Pi multiplied by an input value.': '输入值乘以 π。',
 'Applies an offset to alpha while keeping the range 0 to 1. Useful for blurred alphas that need to shrink.': '给 '
                                                                                                              'Alpha '
                                                                                                              '加偏移同时保持 '
                                                                                                              '0–1，用于需要收缩的模糊 '
                                                                                                              'Alpha。',
 'Time multiplied by speed with an option to use the remainder or time itself.': '时间乘速度，可选取余数还是用原始时间。',
 'Lerp between two values or textures based off of a height map and a transition value.': '按一张高度图和过渡值，在两个值或贴图之间插值。',
 'Makes vectors orthagonal by using the cross product of the vectors.': '用两个向量的叉积让它们正交。',
 'A sine-like function that transitions linearly in the 0-1 range using a period of 1.': '类似正弦，但在 0–1 内线性过渡，周期为 1。',
 'This transforms a vector based on a Z vector and generated orthogonal X and Y vectors. Useful for transforming worldposition based on Hit normals etc.': '按 '
                                                                                                                                                           'Z '
                                                                                                                                                           '向量生成正交的 '
                                                                                                                                                           'X、Y，再变换向量。常用于按命中法线变换世界坐标。',
 'Lerps a NormalMap with 0,0,1': '把法线图和 (0,0,1) 插值。',
 'Applies a texture to the background, similar to a cubemap but uses the same 2d texture for all sides': '给背景贴图，像立方体贴图，但六面用同一张 '
                                                                                                         '2D 图。',
 'Takes two vectors and generates a third orthogonal vector from them. It also ensures that all of the vectors are orthogonal to each other. The first vectors directon is favored over the second.': '由两个向量生成第三个正交向量，三者互相垂直。第一个向量的方向优先。',
 'Creates a radial gradient using the input UV coordinates and applies exponential density with specified density.': '用输入 '
                                                                                                                     'UV '
                                                                                                                     '做径向渐变，按指定密度做指数衰减。',
 'Parallax Occlusion Mapping uses Ray Tracing to find the correct offsets at each point. Keep in mind that the material cost will not be easily trackable using the instruction count or shader complexity view due to the nature of the loops involved. Use the debug emissive colors to get an idea of expense based on your specified Min and Max Step sizes.': '视差遮蔽映射用射线步进找每个点的正确偏移。内部有循环，开销不能用指令数或着色器复杂度视图估算；要看开销，用调试自发光颜色按你设的 '
                                                                                                                                                                                                                                                                                                                                                                   'Min/Max '
                                                                                                                                                                                                                                                                                                                                                                   '步数染色。',
 'Gives a Bell Curve also known as a Normal Distribution': '输出钟形曲线，也就是正态分布。',
 'Draws a box in 3D Space. Controls for size and falloff.': '在三维空间画方框，尺寸和羽化可调。',
 'Uses UV Channel 0 to generate a Diamond Gradient': '用 UV0 生成菱形渐变。',
 'Uses UV Channel 0 to create a radial gradient': '用 UV0 生成径向渐变。',
 'WorldPosition divided by a number and split into common configurations.': '世界坐标除以一个数，再拆成几种常用组合输出。',
 'This will recreate the scenes world position behind a translucent surface.': '重建半透明表面背后的场景世界坐标。',
 'Multiplies an input offset by a number of 2d vectors.': '把输入的偏移乘以若干个二维向量。',
 'Adjusts the hue of an image.': '调整图像的色相。',
 'Convert sRGB to Linear': 'sRGB 转线性。',
 'Mathematically computes the area of two spherecap intersections. This will return the occlusion ratio given a sphere occluder and a light angle. Returns the inverse, so it returns 1 when there was no occlusion of the light cone and 0 when there is full occlusion of the light cone. Units are specified in degrees. Note that this function is used to generate static textures for use in final shading, not meant to be used in realtime.': '用数学方法算两个球冠相交的面积，给定球体遮挡物和光源角度返回遮挡比。返回的是反相值：光锥完全没被遮挡返回 '
                                                                                                                                                                                                                                                                                                                                                                                                                                                      '1，完全遮挡返回 '
                                                                                                                                                                                                                                                                                                                                                                                                                                                      '0，单位是度。这个函数用来离线生成静态贴图，不用于实时。',
 'The input coordinates or vector will be transformed into radial coordinates. In the case of a vector the angle will be output in one channel and the length of the vector in the other.': '把输入坐标或向量转成极坐标：向量时一个通道出角度，另一个出长度。',
 'Stipple pattern/Dither in screen space and time to work well with TemporalAA for things like masked translucency or anisotropic materials': '屏幕空间加时间的点阵抖动，配合 '
                                                                                                                                              'TAA '
                                                                                                                                              '使用，做遮罩半透明或各向异性材质。',
 'Retrieves the tangent basis in world space': '取世界空间的切线基。',
 'Use this material function in conjunction with a rotate about axis based vertex shader to update the vertex normals so they rotate with and match the vertex shaders motion.': '配合绕轴旋转的顶点着色器使用，让顶点法线跟着一起转。',
 'Decodes Pivot Painter Integer As Float Data': '解码 Pivot Painter 里「整数存成浮点」的数据。',
 'Retrieves the camera vector with or without vertex shader offsets.': '取相机向量，可选是否含顶点着色器偏移。',
 'Plug a vector into the function and then preview the output to view the numeric values of the input vector.': '接一个向量进来，预览输出就能看到它的数值。',
 'Transforms a world position into clip space (render buffer uv space).': '把世界坐标转到裁剪空间（渲染缓冲的 UV 空间）。',
 'Seperate outputs for wind strength, speed multiplied by time and a normalized wind vector.': '分别输出风力、速度乘时间、归一化风向。',
 'Rescale 8 bit axis extent texture data information from Pivot Painter 2 Into world space data.': '把 Pivot Painter '
                                                                                                   '2 的 8 '
                                                                                                   '位轴范围贴图数据还原到世界空间。',
 "Transforms Pivot Painter 2.0's local space vector info into world space vectors.": '把 Pivot Painter 2.0 '
                                                                                     '的局部空间向量转成世界空间向量。',
 "Transforms Pivot Painter 2.0's local space position information into world position info.": '把 Pivot Painter 2.0 '
                                                                                              '的局部空间位置转成世界坐标。',
 "Read a parent sub object's texture data using Pivot Painter 2.0 parent index integer as float texture data.": '用 '
                                                                                                                'Pivot '
                                                                                                                'Painter '
                                                                                                                '2.0 '
                                                                                                                '的父级索引，读取父物体的贴图数据。',
 "Returns the object's pivot point in world space. This is not compatible with the pixel shader.": '返回物体枢轴点的世界坐标。不能在像素着色器里用。',
 'Lerp between two values or textures based off of two height map and a transition value.': '按两张高度图和过渡值，在两个值或贴图之间插值。',
 'The darker the Blend texture, the more color in the final result. If the Blend is white, there will be no change.': '混合图越暗，最终颜色越明显；混合图是白色时结果不变。',
 'Divides the Base texture by the inverted Blend texture.': '底色除以取反后的混合色。',
 'Returns the darker of the two values for each pixel.': '每个像素取两者中更暗的。',
 'Subtracts the Blend from the Base, Abs the results to ensure the results are positive.': '底色减混合色，再取绝对值保证为正。',
 'Halves the Blend and Base, combines them together, then partially inverts the results.': '两者各取一半相加，再对结果做部分取反。',
 'Harsher version of Soft Light blend': '柔光模式的加强版。',
 'Returns the lighter of the two values for each pixel.': '每个像素取两者中更亮的。',
 'Adds the two textures then subtracts one from the result': '两者相加，再减 1。',
 'Adds the base and blend together.': '底色与混合色相加。',
 'Linear version of Overlay blend mode, harsh results.': '叠加模式的线性版，结果偏硬。',
 'Gives Texture UV variation that can be used to break up tiling of repetitive textures. It is designed to use displacement maps to create an intersection based on height, and then does a temporal dither. This avoids needing to pass in every texture to be randomized as a texture object and instead the "Shifted UVs" output can be used for regular texture samples. Make sure to set texture samples to MipValueMode: Derivative. Additional Parameters such as Dithering and Scale Variance can be adjusted by creating a material instance of this material.': '给贴图 '
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          'UV '
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          '加变化，打破重复平铺的规律。用位移图按高度做交界，再做时域抖动。这样不用把每张贴图都当参数传进来，把 '
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          'Shifted '
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          'UVs '
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          '接到普通采样节点上就行。采样节点必须设 '
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          'MipValueMode: '
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          'Derivative。抖动、缩放变化等参数可以在材质实例里调。',
 'Base texture input': '底色贴图输入。',
 'Blend texture input': '混合贴图输入。',
 'Position in UV space': 'UV 空间里的位置。',
 'The Center Point location of the box': '方框的中心点位置。',
 "Emulates Photoshop's Overlay blend. The order of inputs does change the result.": '模拟 Photoshop 的叠加混合。输入顺序会改变结果。',
 'The Position Coordinates to measure the box. Default is World Position and can be left default in most cases.': '量方框用的位置坐标。默认世界坐标，多数情况不用改。',
 'Falloff of the edge gradient in units.': '边缘渐变的羽化宽度，单位是距离。',
 'Enter a grayscale heightmap with values between 0-1.': '输入灰度高度图，值在 0–1。',
 'Value used in lerp function.': '插值系数。',
 'Radius in fraction of UV Space': '半径，按 UV 空间的比例。',
 "It's recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the": '建议在 '
                                                                                                                           'custom '
                                                                                                                           'uvs '
                                                                                                                           '输入里算好，输出结果接到后续节点对应的输入。',
 '7 Instructions with parameters 2 without': '带参数 7 条指令，不带 2 条。',
 '11 instructions with parameter 7 without': '带参数 11 条指令，不带 7 条。',
 'Size of texture in worldspace units': '贴图在世界空间里的尺寸（厘米）。',
 'Returns a float3 value that is equal to the objects XYZ scale. This is not compatible with the pixel shader.': '返回等于物体 '
                                                                                                                 'XYZ '
                                                                                                                 '缩放的 '
                                                                                                                 'float3。不能在像素着色器里用。',
 "Returns a scalar value that is equal to the object's X-scale. This is not compatible with the pixel shader.": '返回等于物体 '
                                                                                                                'X '
                                                                                                                '轴缩放的标量。不能在像素着色器里用。',
 "Returns a scalar value that is equal to the object's Y-scale. This is not compatible with the pixel shader.": '返回等于物体 '
                                                                                                                'Y '
                                                                                                                '轴缩放的标量。不能在像素着色器里用。',
 "Returns a scalar value that is equal to the object's Z-scale. This is not compatible with the pixel shader.": '返回等于物体 '
                                                                                                                'Z '
                                                                                                                '轴缩放的标量。不能在像素着色器里用。',
 'The bounds of the cube in X Y Z.': '立方体在 XYZ 三个方向的边界。',
 'Enter a color or texture. This texture Acts as the base.': '输入颜色或贴图，作为底色。',
 'Enter a color or texture. This texture is exposed as the Transistion Phase increases.': '输入颜色或贴图，随过渡相位增大逐渐显现。',
 'Enter a value between 0-1.': '输入 0–1 的值。',
 'Uses cheap contrast function and adds one instruction.': '内部用廉价对比度函数，多一条指令。',
 'Lerped result of value a and b based off of the input heightmap and transition value.': '按高度图和过渡值在 a、b 之间插值的结果。',
 'Blank spacer input does nothing': '占位输入，不起作用。',
 'Pixel Depth Offset is used to give accurate intersection with other meshes as well as shadows cast by other meshes. Will cause a problem with Dynamic Shadows since the original depths will shadow the new offset depths.': '像素深度偏移用来和其他网格以及它们投的阴影精确相交。但会和动态阴影冲突：原始深度会把偏移后的新深度遮住。',
 'Extra calculations need to be done to calculate sphere intersection when the camera is inside, so enable only when needed.': '相机在球体内部时要多做计算才能求交，只在需要时开。',
 'Returns 1 when there was no occlusion of the light cone and 0 when there is full occlusion of the light cone.': '光锥完全没被遮挡返回 '
                                                                                                                  '1，完全遮挡返回 '
                                                                                                                  '0。',
 "Returns the object's pivot point in world space. This only works with the vertex shader.": '返回物体枢轴点的世界坐标。只在顶点着色器里有效。',
 'How many units it takes to fade from 0 to 1': '从 0 渐变到 1 需要多少单位距离。',
 'Offsets the fade': '给渐变加偏移。',
 'Default = False. Computes depth using CameraPos instead of PixelDepth so that it is usable with WorldPositionOffset shaders': '默认关。用相机位置而不是像素深度算深度，这样在用了 '
                                                                                                                                'WorldPositionOffset '
                                                                                                                                '的着色器里也能用。',
 'Custom Mip math needs to know the size of your texture in Pixels': '自己算 mip 时要知道贴图的像素尺寸。',
 'UVs to compute Mips from': '用来算 mip 的 UV。',
 "Texture to be positioned and cropped, make sure it's Address is set to Clamp": '要定位和裁剪的贴图。采样器地址模式必须设成 Clamp。',
 'Default value is texture coordinate 0.': '默认值是 UV0。',
 'New UV location for UV value (0,0).': '(0,0) 这个 UV 点的新位置。',
 'New location for uv location (1,1).': '(1,1) 这个 UV 点的新位置。',
 'False will export an RGB result and True will export a RGBA result.': '关时输出 RGB，开时输出 RGBA。',
 'Max number of displayed integers.': '最多显示几位整数。',
 'Scale factor. Default = 1': '缩放系数，默认 1。',
 'UVs. Only need to plug in if you want a different UV channel.': 'UV。只有想换 UV 通道时才需要接。',
 'Passthrough': '直通。',
 'The alpha can be a 1 if the vector contains a position and a 0 if the basis contains direction.': '向量装的是位置时 Alpha '
                                                                                                    '给 1，装的是方向时给 0。',
 'Gradient along U axis of UV0': '沿 UV0 的 U 轴渐变。',
 'Gradient along V axis of UV0': '沿 UV0 的 V 轴渐变。',
 '0 is default contrast': '0 表示对比度不变。',
 'Default = False': '默认关。',
 'Vector to be used when the normalized vector reaches 0 in length.': '归一化后长度为 0 时用的兜底向量。',
 "Returns 1 if the vector's length was 0. Otherwise, this output returns 0.": '向量长度为 0 时输出 1，否则输出 0。',
 'Returns the fov before expensive conversions are run.': '返回还没做昂贵换算之前的 FOV。',
 'F0 value based on input IOR': '由输入 IOR 算出的 F0。',
 'Insert a tiling normal map or other normal map to blend with the base normal.': '接一张平铺法线图或其他法线图，与基础法线混合。',
 'Multiply pi': '乘以 π。',
 'Pi multiplied by the multiplier value.': '乘数乘以 π 的结果。',
 'Insert a gradient or float value to operate on': '接要处理的渐变或浮点值。',
 'Insert float value. Defaults to 1.': '接浮点值，默认 1。',
 'Constant bias scale the sine wave to a -1 to 1 range if true. The default value is false.': '开启后把正弦波偏置缩放到 −1 到 '
                                                                                              '1。默认关。',
 'Aligns phase with standard sine function. Defaults to true.': '相位对齐标准正弦函数。默认开。',
 'Returns 0-1 linear sine with a period of 1': '输出 0–1 的线性正弦，周期为 1。',
 'Returns 0-1 linear sine with rounded edges with a period of 1': '输出 0–1 的线性正弦，边缘做了圆滑，周期为 1。',
 'Returns 0 or 1 based on whether the slope of the sine wave is traveling downward (0) or upward(1).': '正弦波下降段输出 '
                                                                                                       '0，上升段输出 1。',
 'Input the Vector2 you want swizzled': '接要重排分量的 Vector2。',
 'Input Vector3 you want Swizzled': '接要重排分量的 Vector3。',
 'Center Location will be subtracted from the Transformed Vector which is useful for centering the transformed vectors around something like ObjectPosition for example. Defaults to 0.': '中心点会从变换结果里减掉，用来让变换后的向量以某个点（比如物体位置）为中心。默认 '
                                                                                                                                                                                          '0。',
 'Used to fade the seams between the 6 textures': '用来淡化六张贴图之间的接缝。',
 'Should have highpass run on it and have sRGB unchecked': '这张图要先做高通，并关掉 sRGB。',
 'Multiply against your diffuse': '乘到你的漫反射上。',
 'Add to your normal': '加到你的法线上。',
 'This switch defaults to false.': '这个开关默认关。',
 'Default is true. Adds ~ 20 instructions.': '默认开，多约 20 条指令。',
 'The Texture Object containing your Heightmap': '装高度图的贴图对象。',
 "This is how 'deep' the heightmap is in relation to its width. Typical values are between 0.05 and 0.1.": '高度图相对宽度的「深度」，常用 '
                                                                                                           '0.05–0.1。',
 'The Min steps is how many steps will be used when looking downward at the material. Typically fewer steps are required when looking down since there is less resulting offset.': '垂直看材质时用多少步。垂直看偏移小，步数可以少。',
 'The Max Steps is how many steps will be performed at glancing angles where more steps are typically necessary.': '斜看材质时用多少步。斜看需要的步数更多。',
 'The coordinates to use for mapping. Can be used with worldposition V2 values as well.': '用来做映射的坐标。也可以接世界坐标的二维值。',
 'Which Channel your heightmap texture uses. Uses Alpha channel by Default.': '高度图用哪个通道。默认 Alpha。',
 'The relative point from which the parallax will be applied. When 1 or higher, all parallax will be downwards. When 0, all parallax will be upwards.': '视差从哪个相对点开始。1 '
                                                                                                                                                        '或更大时全部向下偏，0 '
                                                                                                                                                        '时全部向上偏。',
 'If using world coordinates as the UVs, the shader needs to skip the tangent->world transform. This saves a few instructions. Default = FALSE': '用世界坐标当 '
                                                                                                                                                 'UV '
                                                                                                                                                 '时要跳过切线到世界的变换，省几条指令。默认关。',
 'Only used for Pixel Depth Offset. This lets you manually specify the World Size of your texture to skip some expensive instructions that are normally used to determine the UV to World Size.Defaults to False.': '只给像素深度偏移用。手动指定贴图的世界尺寸，省掉反推尺寸的昂贵指令。默认关。',
 'Only used for Pixel Depth Offset. This lets you manually specify the World Size of your texture to skip some expensive instructions that are normally used to determine the UV to World Size.': '只给像素深度偏移用。手动指定贴图的世界尺寸，省掉反推尺寸的昂贵指令。',
 'By default Shadows are disabled for performance. This allows static switching to make the Parallax Only case much cheaper. Occlusion mapping always runs 1 extra step in order to fix an artifact caused by using variable View steps with Fixed shadow steps.': '默认关阴影以省性能，用静态开关让「只做视差」的情况更便宜。遮蔽映射总会多跑一步，修正可变视步数与固定阴影步数不一致造成的瑕疵。',
 'For the occlusion pass, the light vector needs to be specified. It is suggested to use a Material Parameter Collection to define the vector using a simple level or actor blueprint.': '遮蔽计算需要光源向量。建议用材质参数集，在关卡蓝图或 '
                                                                                                                                                                                         'Actor '
                                                                                                                                                                                         '蓝图里设。',
 'How many steps to use for the shadow occlusion pass.': '阴影遮蔽这一步用多少步。',
 'Defines how hard or soft the shadows are. The number is not in degrees since that would cost slightly more to convert to degrees.': '阴影的软硬程度。单位不是度，因为换成度要多花一点指令。',
 'This returns the input UVs with Parallax Offset.': '输入 UV 加上视差偏移后的结果。',
 'The offsets only from the parallax.': '只有视差产生的偏移量。',
 'This is the shadow from the specified light vector. The color is black; to colorize add a color and clamp to 1 before multiplying by your basecolor. This shadow method will be obsolete once pixel depth offset works in the main dynamic shadow pass.': '按指定光源向量算出的阴影，颜色是黑的。要着色就先加颜色并 '
                                                                                                                                                                                                                                                            'clamp '
                                                                                                                                                                                                                                                            '到 '
                                                                                                                                                                                                                                                            '1，再乘到底色上。等像素深度偏移能在主动态阴影流程里用，这个做法就过时了。',
 'World Position accounting for offset. Can be used to map virtual worldposition textures by subtracting this Z value as the vertex normal (or 0,0,1 for a floor).': '算上偏移后的世界坐标。可以做虚拟世界坐标贴图：把这个 '
                                                                                                                                                                     'Z '
                                                                                                                                                                     '当顶点法线减掉（地面用 '
                                                                                                                                                                     '0,0,1）。',
 'The Light Vector Transformed into Tangent Space. Useful for custom effects using the lighting.': '转到切线空间的光源向量。做自定义光照效果用。',
 'The input to map to the curve': '要映射到曲线上的输入。',
 'Takes input on x from -1 to 1 and Returns values of 0-1': '输入 x 取 −1 到 1，输出 0–1。',
 'Takes input on x from -pi to pi and Returns values scaled so the 2d area of the curve equals 1.': '输入 x 取 −π 到 '
                                                                                                    'π，输出经过缩放，使曲线下的二维面积为 '
                                                                                                    '1。',
 'Power Exponent for the Diamond': '菱形的幂次。',
 'Width and Height of the box': '方框的宽和高。',
 'Allows overriding scene depth with custom sampling.': '允许用自定义采样覆盖场景深度。',
 'False by default.': '默认关。',
 'Extra calculations need to be done to calculate sphere intersection when the camera is inside and use real world depths for intersection.': '相机在内部且要用真实世界深度求交时，需要多做计算。',
 'sRGB Value': 'sRGB 值。',
 'This is the angle between the vector to the occluder center and the light vector. In Degrees.': '指向遮挡物中心的向量与光源向量的夹角，单位度。',
 'This is the angle of occlusion from the occluder. As the occluder gets closer to the camera, occlusion reaches 1. As the occluder gets infinitely far from the camera, the occlusion approaches 0. In Degrees.': '遮挡物造成的遮挡角。离相机越近遮挡趋近 '
                                                                                                                                                                                                                   '1，越远趋近 '
                                                                                                                                                                                                                   '0。单位度。',
 'If you only care about the spherecap intersection area, it does not matter if you consider this a light vector or just one of the two cone angles. When using the illumination output, this cone determines the illumination fraction. A larger source angle causes a blurrier penumbra. Specified in Degrees.': '只看球冠相交面积时，这个值当光源向量还是当两个锥角之一都行。用光照输出时，这个锥角决定光照比例；角度越大半影越糊。单位度。',
 'When True, area intersection will be approximated using smoothstep instead of being calculated analytically. Smoothstep gives cleaner results with small light source angles (less than 1.0).': '开启后用 '
                                                                                                                                                                                                  'smoothstep '
                                                                                                                                                                                                  '近似求交，不走解析解。光源角度小于 '
                                                                                                                                                                                                  '1 '
                                                                                                                                                                                                  '度时 '
                                                                                                                                                                                                  'smoothstep '
                                                                                                                                                                                                  '结果更干净。',
 'By default the angles are read as degrees. This option lets you specify the angles in radians to save a few instructions or if you are just hardcore.': '默认角度按度读。开启后按弧度，省几条指令。',
 'Switch the order of the channels exported from the "radial coordinates" output.': '交换「极坐标」输出里两个通道的顺序。',
 'Insert a vector 2 value to retrieve the vectors angle or insert uvs to retrieve radial coordinates. Note that (0,0) is not an acceptable number.': '接 '
                                                                                                                                                     'Vector2 '
                                                                                                                                                     '取角度，或接 '
                                                                                                                                                     'UV '
                                                                                                                                                     '取极坐标。注意 '
                                                                                                                                                     '(0,0) '
                                                                                                                                                     '不行。',
 'This will return the angle of of the input vector or a radial gradient in the case of input uvs.': '输入向量时返回角度；输入 '
                                                                                                     'UV 时返回径向渐变。',
 'Returns the linear length of the input vector or a gradient of distances in the case of uvs.': '输入向量时返回长度；输入 UV '
                                                                                                 '时返回距离渐变。',
 '0=no random 1:random(default)': '0 不随机，1 随机（默认）。',
 '0-1 (if the object is visible).': '0–1（物体可见时）。',
 'A clip space -1 to 1 value.': '裁剪空间 −1 到 1 的值。',
 'Use the same rotation axis used to rotate your models vertices.': '用和旋转模型顶点时相同的旋转轴。',
 'Use the same rotation angle used to rotate your models vertices.': '用和旋转模型顶点时相同的旋转角。',
 'Filled by VertexNormalWS by default': '默认由 VertexNormalWS 填充。',
 'This value modulates the amount of normal deformation. Which means it can be used as a mask.': '控制法线形变量，可以当遮罩用。',
 'When transforming normalized vectors, the pivot for this function should be at the coordinate origin. In most cases this would be 0,0,0': '变换归一化向量时，枢轴要放在原点，多数情况就是 '
                                                                                                                                            '(0,0,0)。',
 'It\'s recommended that this be calculated in the custom uvs input. The resulting output data should then be used as the "BaseNormal" in the BlendAngleCorrectedNormals material function. Your Normal map should be used as the "AdditionalNormal" input. The result should go into the material normal input.': '建议在 '
                                                                                                                                                                                                                                                                                                                   'custom '
                                                                                                                                                                                                                                                                                                                   'uvs '
                                                                                                                                                                                                                                                                                                                   '输入里算好。输出接到 '
                                                                                                                                                                                                                                                                                                                   'BlendAngleCorrectedNormals '
                                                                                                                                                                                                                                                                                                                   '的 '
                                                                                                                                                                                                                                                                                                                   'BaseNormal，你的法线图接 '
                                                                                                                                                                                                                                                                                                                   'AdditionalNormal，结果进材质的法线输入。',
 'Defaults to true': '默认开。',
 'Enter a Vector to view.': '接要查看的向量。',
 'Max number of digits on either side of the decimal place.': '小数点两边各显示几位。',
 'RG_UpperRight BA_LowerLeft': 'RG 在右上，BA 在左下。',
 'Needs tp be replaced with the wind actor when it becomes available': '有风 Actor 之后要换成它。',
 'Normalize Wind Vector': '归一化风向。',
 'Returns wind strength. The magnitude of the wind vector found by calculating distance from the wind vector to 0.': '返回风力，即风向向量到 '
                                                                                                                     '0 '
                                                                                                                     '的距离。',
 'Wind speed multiplied by time.': '风速乘时间。',
 'Standard WindActor node.': '标准 WindActor 节点。',
 'Insert a pivot painter 2 alpha texture component from a texture with a 8 bit alpha extent value. This can be generated by selecting the appropriate option from the alpha output drop down options in the MAXScript.': '接 '
                                                                                                                                                                                                                         'Pivot '
                                                                                                                                                                                                                         'Painter '
                                                                                                                                                                                                                         '2 '
                                                                                                                                                                                                                         '的 '
                                                                                                                                                                                                                         '8 '
                                                                                                                                                                                                                         '位 '
                                                                                                                                                                                                                         'Alpha '
                                                                                                                                                                                                                         '范围贴图分量。在 '
                                                                                                                                                                                                                         'MAXScript '
                                                                                                                                                                                                                         '的 '
                                                                                                                                                                                                                         'alpha '
                                                                                                                                                                                                                         '输出选项里生成。',
 "The output value represents the chosen model's length along a given axis starting at the object's pivot point. The return value can represent values between 8 to 2048 in increments of 8.": '输出是模型从枢轴点起沿指定轴的长度，范围 '
                                                                                                                                                                                               '8–2048，步长 '
                                                                                                                                                                                               '8。',
 'Input RGB vector information from a Pivot Painter 2 texture that output those values.': '接 Pivot Painter 2 输出该值的贴图 '
                                                                                          'RGB。',
 'The input axis vector information has now been transformed to world space.': '输入轴向量已转换到世界空间。',
 'Insert the RGB values of a texture that contain Pivot Painter 2 “Pivot Position (16-bit)” data.': '接含 Pivot '
                                                                                                    'Painter 2「Pivot '
                                                                                                    'Position '
                                                                                                    '(16-bit)」数据的贴图 '
                                                                                                    'RGB。',
 'The output value is the world space location of each model’s pivot point position as it was captured by Pivot Painter.': '输出每个模型枢轴点在 '
                                                                                                                           'Pivot '
                                                                                                                           'Painter '
                                                                                                                           '采集时的世界坐标。',
 "This input assumes that the data is in FLOAT form. If you're reading from a parent index int as float texture please first decode the asset using MaterialFunction'/Engine/Functions/Engine_MaterialFunctions02/ms_PivotPainter2_UnpackIntegerAsFloat.ms_PivotPainter2_UnpackIntegerAsFloat'.": '这个输入要求数据已是浮点形式。如果读的是「整数存成浮点」的父级索引，先用 '
                                                                                                                                                                                                                                                                                                  'ms_PivotPainter2_UnpackIntegerAsFloat '
                                                                                                                                                                                                                                                                                                  '解码。',
 'Providing this value is only nessesary if one would like to determine if this asset is a child of another component.': '只有想判断这个物体是不是别的组件的子物体时才需要接。',
 "Returns the UV coordinates for the parent object's data location.": '返回父物体数据位置对应的 UV。',
 'Returns 1 if the object is a child of another object. Returns 0 otherwise. This requires that the current index be entered in the current index input. The current index can be found using the ms_PivotPainter2_CalculateMeshElementIndex material function if you are referencing your textures using the models uvs.': '物体是子物体时输出 '
                                                                                                                                                                                                                                                                                                                            '1，否则 '
                                                                                                                                                                                                                                                                                                                            '0。需要把当前索引接进 '
                                                                                                                                                                                                                                                                                                                            'current '
                                                                                                                                                                                                                                                                                                                            'index。用 '
                                                                                                                                                                                                                                                                                                                            'UV '
                                                                                                                                                                                                                                                                                                                            '引用贴图时，当前索引可以用 '
                                                                                                                                                                                                                                                                                                                            'ms_PivotPainter2_CalculateMeshElementIndex '
                                                                                                                                                                                                                                                                                                                            '算。',
 'Value used in lerp function. Positive 1 lerps to texture 1': '插值系数。取 1 时插到 texture 1。',
 'Value used in lerp function. Positive 1 lerps to texture 1.': '插值系数。取 1 时插到 texture 1。',
 'This should contain a Texture Object with a Displacement map. Make sure to specify the Height Channel to match your texture.': '这里放位移图。记得把高度通道设成和你贴图一致的。',
 'The base input UVs': '基础 UV。',
 'This is how large the variation pattern should be relative to the base texture.': '变化图案相对基础贴图的大小。',
 'This inputs allows you to change how many random variation bands there are.': '随机变化带的数量。',
 'How much the displacement affects the blend edge location.': '位移对交界位置的影响程度。',
 'Which channel to use': '用哪个通道。',
 'Whether to randomly rotate the texture samples. When enabled, this can cause issues with anisotropic Mip Maps. If this causes issues, consider using the function "Compute Mip Level" as an alternative to DDX,DDY.': '是否随机旋转采样。开启后可能和各向异性 '
                                                                                                                                                                                                                        'mip '
                                                                                                                                                                                                                        '冲突，遇到问题改用 '
                                                                                                                                                                                                                        'Compute '
                                                                                                                                                                                                                        'Mip '
                                                                                                                                                                                                                        'Level。',
 'Enabling Dither uses a pattern to alternate between layers in a way that Temporal Anti Aliasing can smooth out.': '开启后用图案在两层间交替，由 '
                                                                                                                    'TAA '
                                                                                                                    '抹平。',
 'Reads a second displacement sample so that at cell boundaries, both heights will be used when making a height comparison for a more accurate intersection. When false, only one displacement value is used.': '多读一次位移采样，让格子边界处两个高度都参与比较，交界更准。关时只用一个位移值。',
 'The randomly shifted UVs. Plug this pin into your texture UVs.': '随机偏移后的 UV，接到你的贴图采样 UV 上。',
 'To fix mip map artifacts, set your texture samples to MipValueMode: Derivative and use DDX, DDY from this Raw UVs pin. This will ensure the mip maps are calculated from clean unmodified UVs.': '修 '
                                                                                                                                                                                                   'mip '
                                                                                                                                                                                                   '瑕疵：采样节点设 '
                                                                                                                                                                                                   'MipValueMode '
                                                                                                                                                                                                   '= '
                                                                                                                                                                                                   'Derivative，DDX/DDY '
                                                                                                                                                                                                   '接这里。这样 '
                                                                                                                                                                                                   'mip '
                                                                                                                                                                                                   '用未偏移的干净 '
                                                                                                                                                                                                   'UV '
                                                                                                                                                                                                   '算。',
 'This is the random UV offset given to each random sample. The B channel contains the raondom Rotation used to fix up Normals.': '每次随机采样的 '
                                                                                                                                  'UV '
                                                                                                                                  '偏移量。B '
                                                                                                                                  '通道存的是修正法线用的随机旋转角。'}
