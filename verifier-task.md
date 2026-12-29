# 23334｜参数与拆装复验

## 任务

1. 用 Blender 5 打开 无人机.blend（单独下载时为 fixed.blend），在大纲视图选 Drone_Root，进入物体属性 → 自定义属性。以下位置以 Blender 世界坐标为准（容差 0.001），角度按弧度计。可在 Python 控制台输入 bpy.data.objects["对象名"].matrix_world.translation 查看位置。
2. 保持 explode = 0，在 CamTop 下将 arm_length 从 1 依次切换为 0.8、1.25、1。所有电机与对应桨毂应一起内收、外伸、复位，中心在 XY 平面偏差小于 0.001，机身不应平移。仅桨叶缩放或电机滞留均判失败。
3. 将 gimbal_pitch 从 0 调到 -0.4，GimbalPitchGrp 局部 X 应转至 -0.4 弧度，LensGlass 世界 Z 从 -0.700 降至 -0.81916，双镜头随吊架一起转动。归零后将 led_power 从 1 调低到 0 再恢复 1，观察 NoseEye 发光变化。切换 CamExplode，explode 取 0、0.5、1、0 时 Motor0 世界 Z 应为 0.085、-0.140、-0.365、0.085。
4. 恢复 CamMain 和初始参数，检查地面恢复、组件无残余分解位移。任何一项不符都应记录对象、参数和实测值。关闭时无需保存。
