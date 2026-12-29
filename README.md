# 23334｜六旋翼工业巡检无人机

使用 Blender 5.0.0 打开 **无人机.blend**。在大纲视图选择 **Drone_Root**，进入「物体属性 → 自定义属性」。逐项修改参数后恢复默认，再试下一项。控制器直接驱动原生部件，无需安装插件。

## 文件清单

| 文件 | 用途 |
|---|---|
| 无人机.blend | 原生工程；单独下载的 fixed.blend 为同版文件 |
| README.md | 工程、参数和对象索引 |
| RIGHTS.md | 作品来源与授权范围 |
| verifier-task.md | 可独立执行的编辑任务与判定标准 |
| check_gt.py | Blender 后台验证脚本 |
| screenshots/01-main.png | 整机全景 |
| screenshots/02-detail.png | 关键结构近景 |
| screenshots/03-top.png | 顶视布局与桨轴分布 |
| screenshots/04-side.png | 侧向装配关系 |
| screenshots/05-edit.png | explode=1 的分解形态，与第一张装配态对照 |

单独下载的截图省略序号前缀。设定日期：2026-12-22 CST（中国标准时间）。模型、参数及程序材质为本单制作；取值按产品相对比例设定。五个视角对应同一工程。对象和约束统计以 Blender Python 对当前场景的回读为准。

## 原生结构与操作

深炭折面机身、六根碳纹机臂、橙色识别环、双镜头俯仰云台与缓震支架、双腿滑橇，暗色混凝土摄影棚。镜头组有独立的 LensGlass 和 Lens2Glass，控制参数用于俯仰。

- arm_length 0.8–1.25（默认 1）：机身中心到每台电机的平面半径倍率；刚性末端与臂管分开。六组电机和桨毂不随臂长变形。
- prop_angle −6.283–6.283 rad、gimbal_pitch −0.7–0.7 rad、explode 0–1，均默认 0。
- led_power 0–2（默认 1）控制机头 NoseEye 发光；spot_power 0–2（默认 1）独立控制棚拍聚光池。
- 机位 CamMain 全景、CamSide 后低视、CamTop 俯视、CamDetail 双镜近景、CamExplode 装配分解（设 explode=1）。

主体、按键与接口分区：Hull、TopShell；顶盖电源键 PowerButton、底座 PowerBezel；侧接口 SidePort1、SidePort-1 和电池端口 BattPort0 至 BattPort5。分件可独立选中。静物工程，时间线无动画动作，无骨骼、仿真或 Geometry Nodes。保留物体层级、修改器、驱动器和旋转限制约束。金属和塑料使用 Principled BSDF 节点材质，无需另行下载贴图。材质节点组 **Status | LED response** 将 led_power 乘以 0.36，输出至状态灯的自发光强度。led_power 调节 PowerButton 与机头灯 NoseEye；取 0、1、2 时，状态灯组的输出分别为 0、0.36、0.72。

场景预设 CYCLES，768 × 432，100%，64 采样。切换至分解机位时请手动设置 explode=1。恢复 explode=0 并切回 CamMain 即可复原，地面随状态自动切换。分解态仅用于结构展示。

## 根对象参数

| 属性 | 默认值 | 范围 | 单位 |
|---|---:|---|---|
| explode | 0 | 0 至 1 | 进度（无量纲） |
| arm_length | 1 | 0.8 至 1.25 | 倍率（无量纲） |
| prop_angle | 0 | -6.283 至 6.283 | 弧度 |
| gimbal_pitch | 0 | -0.7 至 0.7 | 弧度 |
| led_power | 1 | 0 至 2 | 倍率（无量纲） |
| spot_power | 1 | 0 至 2 | 倍率（无量纲） |

## 验证

在文件所在目录运行：

    blender -b 无人机.blend --python check_gt.py

若使用单独下载的工程，将命令中的文件名替换为 fixed.blend。成功时应看到 PASS objects、PASS parameters、PASS packed-resources，进程退出码 0。脚本检查关键对象、限转约束、脚底与地面、臂长变化和复位、桨轴对应、灯光材质输入及未打包外链，运行后不保存。任一 FAIL、缺资源、发现穿模或意外悬空均须复核。自动检查只覆盖指定样点，其余参数请按 verifier-task.md 和上表逐项操作并检查。

## 对象清单

场景共 294 个对象、199 个物体修改器、1 条物体约束。约束对象：GimbalPitchGrp（LIMIT_ROTATION）。下表含默认不参与渲染的辅助件与可编辑备件。末列记录对象自身在默认态的渲染隐藏开关。

| 对象名 | 类型 | 父对象 | 活动材质 | 隐藏 |
|---|---|---|---|---|
| AntennaFin-1 | MESH | TopShellGrp | DarkMetal | 否 |
| AntennaFin1 | MESH | TopShellGrp | DarkMetal | 否 |
| ArmBand0 | MESH | ArmGrp0 | AccentOrange | 否 |
| ArmBand1 | MESH | ArmGrp1 | AccentOrange | 否 |
| ArmBand2 | MESH | ArmGrp2 | AccentOrange | 否 |
| ArmBand3 | MESH | ArmGrp3 | AccentOrange | 否 |
| ArmBand4 | MESH | ArmGrp4 | AccentOrange | 否 |
| ArmBand5 | MESH | ArmGrp5 | AccentOrange | 否 |
| ArmClamp0 | MESH | ArmGrp0 | DarkMetal | 否 |
| ArmClamp1 | MESH | ArmGrp1 | DarkMetal | 否 |
| ArmClamp2 | MESH | ArmGrp2 | DarkMetal | 否 |
| ArmClamp3 | MESH | ArmGrp3 | DarkMetal | 否 |
| ArmClamp4 | MESH | ArmGrp4 | DarkMetal | 否 |
| ArmClamp5 | MESH | ArmGrp5 | DarkMetal | 否 |
| ArmCollar0 | MESH | ArmGrp0 | Carbon | 否 |
| ArmCollar1 | MESH | ArmGrp1 | Carbon | 否 |
| ArmCollar2 | MESH | ArmGrp2 | Carbon | 否 |
| ArmCollar3 | MESH | ArmGrp3 | Carbon | 否 |
| ArmCollar4 | MESH | ArmGrp4 | Carbon | 否 |
| ArmCollar5 | MESH | ArmGrp5 | Carbon | 否 |
| ArmGrp0 | EMPTY | Drone_Root | — | 否 |
| ArmGrp1 | EMPTY | Drone_Root | — | 否 |
| ArmGrp2 | EMPTY | Drone_Root | — | 否 |
| ArmGrp3 | EMPTY | Drone_Root | — | 否 |
| ArmGrp4 | EMPTY | Drone_Root | — | 否 |
| ArmGrp5 | EMPTY | Drone_Root | — | 否 |
| ArmTube0 | MESH | ArmGrp0 | Carbon | 否 |
| ArmTube1 | MESH | ArmGrp1 | Carbon | 否 |
| ArmTube2 | MESH | ArmGrp2 | Carbon | 否 |
| ArmTube3 | MESH | ArmGrp3 | Carbon | 否 |
| ArmTube4 | MESH | ArmGrp4 | Carbon | 否 |
| ArmTube5 | MESH | ArmGrp5 | Carbon | 否 |
| BattLatch-1 | MESH | BatteryGrp | DarkMetal | 否 |
| BattLatch1 | MESH | BatteryGrp | DarkMetal | 否 |
| BattPort0 | MESH | BatteryGrp | DarkMetal | 否 |
| BattPort1 | MESH | BatteryGrp | DarkMetal | 否 |
| BattPort2 | MESH | BatteryGrp | DarkMetal | 否 |
| BattPort3 | MESH | BatteryGrp | DarkMetal | 否 |
| BattPort4 | MESH | BatteryGrp | DarkMetal | 否 |
| BattPort5 | MESH | BatteryGrp | DarkMetal | 否 |
| BattRail-1 | MESH | BatteryGrp | DarkMetal | 否 |
| BattRail1 | MESH | BatteryGrp | DarkMetal | 否 |
| BattTrim-1 | MESH | BatteryGrp | AccentOrange | 否 |
| BattTrim1 | MESH | BatteryGrp | AccentOrange | 否 |
| BattVent-1_0 | MESH | BatteryGrp | DarkMetal | 否 |
| BattVent-1_1 | MESH | BatteryGrp | DarkMetal | 否 |
| BattVent-1_2 | MESH | BatteryGrp | DarkMetal | 否 |
| BattVent-1_3 | MESH | BatteryGrp | DarkMetal | 否 |
| BattVent1_0 | MESH | BatteryGrp | DarkMetal | 否 |
| BattVent1_1 | MESH | BatteryGrp | DarkMetal | 否 |
| BattVent1_2 | MESH | BatteryGrp | DarkMetal | 否 |
| BattVent1_3 | MESH | BatteryGrp | DarkMetal | 否 |
| BatteryBox | MESH | BatteryGrp | HullCharcoal | 否 |
| BatteryGrp | EMPTY | Drone_Root | — | 否 |
| BatteryPanel | MESH | BatteryGrp | DarkMetal | 否 |
| BatteryRing | MESH | BatteryGrp | LEDBlue | 否 |
| BatteryStripe | MESH | BatteryGrp | AccentOrange | 否 |
| CamBody | MESH | GimbalPitchGrp | HullCharcoal | 否 |
| CamDetail | CAMERA | — | — | 否 |
| CamExplode | CAMERA | — | — | 否 |
| CamFacePlate | MESH | GimbalPitchGrp | TopShell | 否 |
| CamMain | CAMERA | — | — | 否 |
| CamSensorWin | MESH | GimbalPitchGrp | LensGlass | 否 |
| CamSide | CAMERA | — | — | 否 |
| CamSideCap-1 | MESH | GimbalPitchGrp | Carbon | 否 |
| CamSideCap1 | MESH | GimbalPitchGrp | Carbon | 否 |
| CamTop | CAMERA | — | — | 否 |
| CamTopBox | MESH | GimbalPitchGrp | DarkMetal | 否 |
| CamVent0 | MESH | GimbalPitchGrp | DarkMetal | 否 |
| CamVent1 | MESH | GimbalPitchGrp | DarkMetal | 否 |
| CamVent2 | MESH | GimbalPitchGrp | DarkMetal | 否 |
| ClampBolt0_0 | MESH | ArmGrp0 | DarkMetal | 否 |
| ClampBolt0_1 | MESH | ArmGrp0 | DarkMetal | 否 |
| ClampBolt1_0 | MESH | ArmGrp1 | DarkMetal | 否 |
| ClampBolt1_1 | MESH | ArmGrp1 | DarkMetal | 否 |
| ClampBolt2_0 | MESH | ArmGrp2 | DarkMetal | 否 |
| ClampBolt2_1 | MESH | ArmGrp2 | DarkMetal | 否 |
| ClampBolt3_0 | MESH | ArmGrp3 | DarkMetal | 否 |
| ClampBolt3_1 | MESH | ArmGrp3 | DarkMetal | 否 |
| ClampBolt4_0 | MESH | ArmGrp4 | DarkMetal | 否 |
| ClampBolt4_1 | MESH | ArmGrp4 | DarkMetal | 否 |
| ClampBolt5_0 | MESH | ArmGrp5 | DarkMetal | 否 |
| ClampBolt5_1 | MESH | ArmGrp5 | DarkMetal | 否 |
| DampBall0 | MESH | GimbalGrp | PropBlack | 否 |
| DampBall1 | MESH | GimbalGrp | PropBlack | 否 |
| DampBall2 | MESH | GimbalGrp | PropBlack | 否 |
| DampBall3 | MESH | GimbalGrp | PropBlack | 否 |
| Drone_Root | EMPTY | — | — | 否 |
| FillArea | LIGHT | — | — | 否 |
| FootBar0 | MESH | LegGrp0 | Carbon | 否 |
| FootBar1 | MESH | LegGrp1 | Carbon | 否 |
| FootCap0_0 | MESH | LegGrp0 | DarkMetal | 否 |
| FootCap0_1 | MESH | LegGrp0 | DarkMetal | 否 |
| FootCap1_0 | MESH | LegGrp1 | DarkMetal | 否 |
| FootCap1_1 | MESH | LegGrp1 | DarkMetal | 否 |
| GPSFlange0 | MESH | TopShellGrp | DarkMetal | 否 |
| GPSFlange1 | MESH | TopShellGrp | DarkMetal | 否 |
| GPSPuck0 | MESH | TopShellGrp | GPSWhite | 否 |
| GPSPuck1 | MESH | TopShellGrp | GPSWhite | 否 |
| GPSStalk0 | MESH | TopShellGrp | DarkMetal | 否 |
| GPSStalk1 | MESH | TopShellGrp | DarkMetal | 否 |
| GimbalArm-1 | MESH | GimbalGrp | Carbon | 否 |
| GimbalArm1 | MESH | GimbalGrp | Carbon | 否 |
| GimbalCable | MESH | Drone_Root | DarkMetal | 否 |
| GimbalGrp | EMPTY | Drone_Root | — | 否 |
| GimbalMountPost | MESH | GimbalGrp | DarkMetal | 否 |
| GimbalPitchGrp | EMPTY | GimbalGrp | — | 否 |
| GimbalPlateBot | MESH | GimbalGrp | DarkMetal | 否 |
| GimbalPlateTop | MESH | GimbalGrp | DarkMetal | 否 |
| GimbalYaw | MESH | GimbalGrp | Carbon | 否 |
| GimbalYawRing | MESH | GimbalGrp | AccentOrange | 否 |
| Ground | MESH | — | Concrete | 否 |
| Hull | MESH | Drone_Root | HullCharcoal | 否 |
| HullSeam-1 | MESH | Drone_Root | DarkMetal | 否 |
| HullSeam1 | MESH | Drone_Root | DarkMetal | 否 |
| KeyArea | LIGHT | — | — | 否 |
| LegBolt0_0 | MESH | LegGrp0 | DarkMetal | 否 |
| LegBolt0_1 | MESH | LegGrp0 | DarkMetal | 否 |
| LegBolt1_0 | MESH | LegGrp1 | DarkMetal | 否 |
| LegBolt1_1 | MESH | LegGrp1 | DarkMetal | 否 |
| LegFlange0 | MESH | LegGrp0 | DarkMetal | 否 |
| LegFlange1 | MESH | LegGrp1 | DarkMetal | 否 |
| LegGrp0 | EMPTY | Drone_Root | — | 否 |
| LegGrp1 | EMPTY | Drone_Root | — | 否 |
| LegSocket0 | MESH | LegGrp0 | DarkMetal | 否 |
| LegSocket1 | MESH | LegGrp1 | DarkMetal | 否 |
| LegTube0 | MESH | LegGrp0 | Carbon | 否 |
| LegTube1 | MESH | LegGrp1 | Carbon | 否 |
| Lens2 machined bezel | MESH | GimbalPitchGrp | AccentOrange | 否 |
| Lens2Barrel | MESH | GimbalPitchGrp | DarkMetal | 否 |
| Lens2Glass | MESH | GimbalPitchGrp | LensGlass | 否 |
| LensAperture | MESH | GimbalPitchGrp | PropBlack | 否 |
| LensBarrel | MESH | GimbalPitchGrp | DarkMetal | 否 |
| LensBarrelB | MESH | GimbalPitchGrp | Carbon | 否 |
| LensGlass | MESH | GimbalPitchGrp | LensGlass | 否 |
| LensInner | MESH | GimbalPitchGrp | LensGlass | 否 |
| LensOrangeRing | MESH | GimbalPitchGrp | AccentOrange | 否 |
| LensPupil | MESH | GimbalPitchGrp | PropBlack | 否 |
| LensRib0 | MESH | GimbalPitchGrp | Carbon | 否 |
| LensRib1 | MESH | GimbalPitchGrp | Carbon | 否 |
| LensRib2 | MESH | GimbalPitchGrp | Carbon | 否 |
| LowerTrim-1 | MESH | Drone_Root | AccentOrange | 否 |
| LowerTrim1 | MESH | Drone_Root | AccentOrange | 否 |
| Motor0 | MESH | MotorGrp0 | DarkMetal | 否 |
| Motor1 | MESH | MotorGrp1 | DarkMetal | 否 |
| Motor2 | MESH | MotorGrp2 | DarkMetal | 否 |
| Motor3 | MESH | MotorGrp3 | DarkMetal | 否 |
| Motor4 | MESH | MotorGrp4 | DarkMetal | 否 |
| Motor5 | MESH | MotorGrp5 | DarkMetal | 否 |
| MotorGrp0 | EMPTY | ArmGrp0 | — | 否 |
| MotorGrp1 | EMPTY | ArmGrp1 | — | 否 |
| MotorGrp2 | EMPTY | ArmGrp2 | — | 否 |
| MotorGrp3 | EMPTY | ArmGrp3 | — | 否 |
| MotorGrp4 | EMPTY | ArmGrp4 | — | 否 |
| MotorGrp5 | EMPTY | ArmGrp5 | — | 否 |
| MotorPod0 | MESH | MotorGrp0 | HullCharcoal | 否 |
| MotorPod1 | MESH | MotorGrp1 | HullCharcoal | 否 |
| MotorPod2 | MESH | MotorGrp2 | HullCharcoal | 否 |
| MotorPod3 | MESH | MotorGrp3 | HullCharcoal | 否 |
| MotorPod4 | MESH | MotorGrp4 | HullCharcoal | 否 |
| MotorPod5 | MESH | MotorGrp5 | HullCharcoal | 否 |
| MotorPodPlate0 | MESH | MotorGrp0 | AccentOrange | 否 |
| MotorPodPlate1 | MESH | MotorGrp1 | AccentOrange | 否 |
| MotorPodPlate2 | MESH | MotorGrp2 | AccentOrange | 否 |
| MotorPodPlate3 | MESH | MotorGrp3 | AccentOrange | 否 |
| MotorPodPlate4 | MESH | MotorGrp4 | AccentOrange | 否 |
| MotorPodPlate5 | MESH | MotorGrp5 | AccentOrange | 否 |
| MotorRing0 | MESH | MotorGrp0 | Carbon | 否 |
| MotorRing1 | MESH | MotorGrp1 | Carbon | 否 |
| MotorRing2 | MESH | MotorGrp2 | Carbon | 否 |
| MotorRing3 | MESH | MotorGrp3 | Carbon | 否 |
| MotorRing4 | MESH | MotorGrp4 | Carbon | 否 |
| MotorRing5 | MESH | MotorGrp5 | Carbon | 否 |
| MotorRingB0 | MESH | MotorGrp0 | DarkMetal | 否 |
| MotorRingB1 | MESH | MotorGrp1 | DarkMetal | 否 |
| MotorRingB2 | MESH | MotorGrp2 | DarkMetal | 否 |
| MotorRingB3 | MESH | MotorGrp3 | DarkMetal | 否 |
| MotorRingB4 | MESH | MotorGrp4 | DarkMetal | 否 |
| MotorRingB5 | MESH | MotorGrp5 | DarkMetal | 否 |
| MotorShaft0 | MESH | MotorGrp0 | DarkMetal | 否 |
| MotorShaft1 | MESH | MotorGrp1 | DarkMetal | 否 |
| MotorShaft2 | MESH | MotorGrp2 | DarkMetal | 否 |
| MotorShaft3 | MESH | MotorGrp3 | DarkMetal | 否 |
| MotorShaft4 | MESH | MotorGrp4 | DarkMetal | 否 |
| MotorShaft5 | MESH | MotorGrp5 | DarkMetal | 否 |
| MotorSlot0_0 | MESH | MotorGrp0 | PropBlack | 否 |
| MotorSlot0_1 | MESH | MotorGrp0 | PropBlack | 否 |
| MotorSlot0_2 | MESH | MotorGrp0 | PropBlack | 否 |
| MotorSlot0_3 | MESH | MotorGrp0 | PropBlack | 否 |
| MotorSlot0_4 | MESH | MotorGrp0 | PropBlack | 否 |
| MotorSlot0_5 | MESH | MotorGrp0 | PropBlack | 否 |
| MotorSlot1_0 | MESH | MotorGrp1 | PropBlack | 否 |
| MotorSlot1_1 | MESH | MotorGrp1 | PropBlack | 否 |
| MotorSlot1_2 | MESH | MotorGrp1 | PropBlack | 否 |
| MotorSlot1_3 | MESH | MotorGrp1 | PropBlack | 否 |
| MotorSlot1_4 | MESH | MotorGrp1 | PropBlack | 否 |
| MotorSlot1_5 | MESH | MotorGrp1 | PropBlack | 否 |
| MotorSlot2_0 | MESH | MotorGrp2 | PropBlack | 否 |
| MotorSlot2_1 | MESH | MotorGrp2 | PropBlack | 否 |
| MotorSlot2_2 | MESH | MotorGrp2 | PropBlack | 否 |
| MotorSlot2_3 | MESH | MotorGrp2 | PropBlack | 否 |
| MotorSlot2_4 | MESH | MotorGrp2 | PropBlack | 否 |
| MotorSlot2_5 | MESH | MotorGrp2 | PropBlack | 否 |
| MotorSlot3_0 | MESH | MotorGrp3 | PropBlack | 否 |
| MotorSlot3_1 | MESH | MotorGrp3 | PropBlack | 否 |
| MotorSlot3_2 | MESH | MotorGrp3 | PropBlack | 否 |
| MotorSlot3_3 | MESH | MotorGrp3 | PropBlack | 否 |
| MotorSlot3_4 | MESH | MotorGrp3 | PropBlack | 否 |
| MotorSlot3_5 | MESH | MotorGrp3 | PropBlack | 否 |
| MotorSlot4_0 | MESH | MotorGrp4 | PropBlack | 否 |
| MotorSlot4_1 | MESH | MotorGrp4 | PropBlack | 否 |
| MotorSlot4_2 | MESH | MotorGrp4 | PropBlack | 否 |
| MotorSlot4_3 | MESH | MotorGrp4 | PropBlack | 否 |
| MotorSlot4_4 | MESH | MotorGrp4 | PropBlack | 否 |
| MotorSlot4_5 | MESH | MotorGrp4 | PropBlack | 否 |
| MotorSlot5_0 | MESH | MotorGrp5 | PropBlack | 否 |
| MotorSlot5_1 | MESH | MotorGrp5 | PropBlack | 否 |
| MotorSlot5_2 | MESH | MotorGrp5 | PropBlack | 否 |
| MotorSlot5_3 | MESH | MotorGrp5 | PropBlack | 否 |
| MotorSlot5_4 | MESH | MotorGrp5 | PropBlack | 否 |
| MotorSlot5_5 | MESH | MotorGrp5 | PropBlack | 否 |
| NavLED0 | MESH | MotorGrp0 | LEDBlue | 否 |
| NavLED1 | MESH | MotorGrp1 | LEDRed | 否 |
| NavLED2 | MESH | MotorGrp2 | LEDRed | 否 |
| NavLED3 | MESH | MotorGrp3 | LEDRed | 否 |
| NavLED4 | MESH | MotorGrp4 | LEDRed | 否 |
| NavLED5 | MESH | MotorGrp5 | LEDBlue | 否 |
| NoseCam2 | MESH | Drone_Root | LensGlass | 否 |
| NoseCam3 | MESH | Drone_Root | LensGlass | 否 |
| NoseEye | MESH | Drone_Root | Headlight • adjustable | 否 |
| NoseEyeRing | MESH | Drone_Root | DarkMetal | 否 |
| NosePanel | MESH | Drone_Root | DarkMetal | 否 |
| NoseVent0 | MESH | Drone_Root | DarkMetal | 否 |
| NoseVent1 | MESH | Drone_Root | DarkMetal | 否 |
| NoseVent2 | MESH | Drone_Root | DarkMetal | 否 |
| NoseVent3 | MESH | Drone_Root | DarkMetal | 否 |
| PitchMotor-1 | MESH | GimbalGrp | DarkMetal | 否 |
| PitchMotor1 | MESH | GimbalGrp | DarkMetal | 否 |
| PowerBezel | MESH | TopShellGrp | DarkMetal | 否 |
| PowerButton | MESH | TopShellGrp | Status &#124; Power | 否 |
| Prop0 | MESH | MotorGrp0 | PropBlack | 否 |
| Prop0Tip-1 | MESH | Prop0 | AccentOrange | 否 |
| Prop0Tip1 | MESH | Prop0 | AccentOrange | 否 |
| Prop1 | MESH | MotorGrp1 | PropBlack | 否 |
| Prop1Tip-1 | MESH | Prop1 | AccentOrange | 否 |
| Prop1Tip1 | MESH | Prop1 | AccentOrange | 否 |
| Prop2 | MESH | MotorGrp2 | PropBlack | 否 |
| Prop2Tip-1 | MESH | Prop2 | AccentOrange | 否 |
| Prop2Tip1 | MESH | Prop2 | AccentOrange | 否 |
| Prop3 | MESH | MotorGrp3 | PropBlack | 否 |
| Prop3Tip-1 | MESH | Prop3 | AccentOrange | 否 |
| Prop3Tip1 | MESH | Prop3 | AccentOrange | 否 |
| Prop4 | MESH | MotorGrp4 | PropBlack | 否 |
| Prop4Tip-1 | MESH | Prop4 | AccentOrange | 否 |
| Prop4Tip1 | MESH | Prop4 | AccentOrange | 否 |
| Prop5 | MESH | MotorGrp5 | PropBlack | 否 |
| Prop5Tip-1 | MESH | Prop5 | AccentOrange | 否 |
| Prop5Tip1 | MESH | Prop5 | AccentOrange | 否 |
| PropHub0 | MESH | MotorGrp0 | DarkMetal | 否 |
| PropHub1 | MESH | MotorGrp1 | DarkMetal | 否 |
| PropHub2 | MESH | MotorGrp2 | DarkMetal | 否 |
| PropHub3 | MESH | MotorGrp3 | DarkMetal | 否 |
| PropHub4 | MESH | MotorGrp4 | DarkMetal | 否 |
| PropHub5 | MESH | MotorGrp5 | DarkMetal | 否 |
| RimArea | LIGHT | — | — | 否 |
| SidePanel-1 | MESH | Drone_Root | TopShell | 否 |
| SidePanel1 | MESH | Drone_Root | TopShell | 否 |
| SidePort-1 | MESH | Drone_Root | DarkMetal | 否 |
| SidePort1 | MESH | Drone_Root | DarkMetal | 否 |
| SideVent-1_0 | MESH | Drone_Root | DarkMetal | 否 |
| SideVent-1_1 | MESH | Drone_Root | DarkMetal | 否 |
| SideVent-1_2 | MESH | Drone_Root | DarkMetal | 否 |
| SideVent-1_3 | MESH | Drone_Root | DarkMetal | 否 |
| SideVent-1_4 | MESH | Drone_Root | DarkMetal | 否 |
| SideVent1_0 | MESH | Drone_Root | DarkMetal | 否 |
| SideVent1_1 | MESH | Drone_Root | DarkMetal | 否 |
| SideVent1_2 | MESH | Drone_Root | DarkMetal | 否 |
| SideVent1_3 | MESH | Drone_Root | DarkMetal | 否 |
| SideVent1_4 | MESH | Drone_Root | DarkMetal | 否 |
| Softbox · optics | LIGHT | — | — | 否 |
| SpotPool | LIGHT | — | — | 否 |
| TopScrew0 | MESH | TopShellGrp | DarkMetal | 否 |
| TopScrew1 | MESH | TopShellGrp | DarkMetal | 否 |
| TopScrew2 | MESH | TopShellGrp | DarkMetal | 否 |
| TopScrew3 | MESH | TopShellGrp | DarkMetal | 否 |
| TopScrew4 | MESH | TopShellGrp | DarkMetal | 否 |
| TopScrew5 | MESH | TopShellGrp | DarkMetal | 否 |
| TopShell | MESH | TopShellGrp | TopShell | 否 |
| TopShellGrp | EMPTY | Drone_Root | — | 否 |
| TopStripe-1 | MESH | TopShellGrp | AccentOrange | 否 |
| TopStripe1 | MESH | TopShellGrp | AccentOrange | 否 |
| TopStripeB-1 | MESH | TopShellGrp | AccentOrange | 否 |
| TopStripeB1 | MESH | TopShellGrp | AccentOrange | 否 |
| Yaw crossmember | MESH | GimbalGrp | DarkMetal | 否 |
