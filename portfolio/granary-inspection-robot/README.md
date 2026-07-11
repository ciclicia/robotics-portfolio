# Granary Inspection Robot | 粮仓巡检机器人

An auger-driven inspection robot concept designed for movement inside loose corn grain. The project combines mechanical packaging, screw propulsion, drivetrain design, 3D-printed components, sheet-metal structure, and an AI-assisted CAD workflow for generating screw geometry.

面向玉米粮仓松散颗粒介质的螺杆推进巡检机器人概念。项目包含机械封装、螺杆推进、动力传输、3D 打印零件、钣金结构，以及用于生成螺杆几何的 AI 辅助 CAD 工作流。

> Status: prototype / portfolio documentation. The full SolidWorks development folder contains vendor CAD, broken references, and experimental files, so this page focuses on the clean design story and reviewable assets.
>
> 状态：原型 / 作品集文档。完整 SolidWorks 开发目录包含商品件模型、断裂引用和实验文件，因此本页只展示清晰的设计叙事和可审查资产。

## Problem | 问题背景

Conventional wheeled robots struggle in loose granular media. Corn grain behaves more like a shifting fluid-solid mixture than a rigid floor: wheels sink, sliding resistance changes with depth, and the robot must avoid contaminating stored grain.

普通轮式机器人很难在松散颗粒介质中稳定运动。玉米颗粒更像不断流动的固液混合介质，而不是刚性地面：轮子容易下陷，阻力随深度变化，同时设备还要避免污染储粮。

The design goal was to build a compact robot platform that can:

设计目标是构建一台紧凑机器人平台，使其能够：

- move through loose grain using screw propulsion | 使用螺杆推进在粮堆中运动
- keep drivetrain torque balanced across left and right sides | 保持左右传动扭矩平衡
- package electronics, battery, motors, and sensors inside a protected cabin | 将电子、电池、电机和传感器封装在受保护机舱内
- reduce drag with fairings and low-friction surface treatment | 通过整流外形和低摩擦表面降低阻力
- provide enough mechanical access for assembly and maintenance | 保留装配与维护空间

## System Overview | 系统概览

The robot uses a left-right symmetric four-screw propulsion layout. Each side has two auger screws in series. A pair of geared DC motors drives a T-shaped gearbox through intermediate shafts and jaw couplings. The gearbox reverses and distributes power to the left and right screw groups.

机器人采用左右对称四螺杆推进布局。每侧前后串联两根螺杆。双减速直流电机通过中间轴与梅花联轴器驱动 T 型齿轮箱，再由齿轮箱换向并分配动力到左右螺杆组。

![Assembly layout](../../装配图.png)

Key modules | 关键模块：

- Q235 galvanized sheet-metal cabin as the main load-bearing body | Q235 热镀锌钣金机舱作为主承力结构
- four PETG screw modules built around steel shafts | 四组钢芯 + PETG 螺杆模块
- dual geared DC motors | 双减速直流电机
- jaw couplings and rigid shaft couplings | 梅花联轴器与刚性联轴器
- T-shaped bevel gearbox for power distribution | T 型锥齿轮箱分配动力
- servo-driven front shovel / pitch adjustment mechanism | 舵机驱动前铲 / 俯仰调节机构
- vibration motor for assisting sinking into dense grain | 振动电机辅助下潜
- internal battery, power distribution, control boards, and camera module | 内部电池、分电、控制板和相机模块

## Drivetrain | 动力传输

```text
Geared DC motor
-> jaw coupling
-> intermediate shaft
-> jaw coupling
-> T-shaped bevel gearbox
-> rigid coupling
-> serial left/right auger screw modules
```

```text
减速直流电机
-> 梅花联轴器
-> 中间轴
-> 梅花联轴器
-> T 型锥齿轮箱
-> 刚性联轴器
-> 左右串联螺杆组
```

![Power transmission diagram](../../T型动力传输方框图.png)

Design decisions | 设计取舍：

- Opposite screw handedness on left and right sides is paired with opposite output rotation, producing forward thrust while cancelling reaction torque. | 左右螺杆采用相反旋向，并配合齿轮箱反向输出，在产生同向推力的同时抵消反作用扭矩。
- Jaw couplings tolerate minor alignment error and reduce shock load during motor startup. | 梅花联轴器补偿装配误差，并降低电机启动冲击。
- Rigid couplings are used near the screw shafts to preserve torque transfer in high-resistance grain. | 螺杆端使用刚性联轴器，保证高阻力工况下的扭矩传递。
- Clamp-style shaft connections reduce machining complexity compared with keyed shafts. | 抱紧式轴连接降低键槽加工复杂度。

## Screw Propulsion | 螺杆推进

The screw module is the core mechanism. Early concepts were difficult to model directly in SolidWorks when variable pitch and editable geometry were needed, so a CadQuery/OpenCascade generator was used to create a STEP model for import back into SolidWorks.

螺杆模块是核心机构。早期在 SolidWorks 中直接建可编辑变螺距几何较困难，因此使用 CadQuery/OpenCascade 生成 STEP 实体，再导入 SolidWorks 继续检查和装配。

[View screw generator notes | 查看螺杆生成器说明](../../grain_screw_concept/README.md)

| Parameter | Value |
| --- | ---: |
| Total length / 总长 | 160 mm |
| Steel shaft diameter / 钢轴直径 | 8 mm |
| Plastic hub outer diameter / 塑料套管外径 | 20 mm |
| Screw outer diameter / 螺杆外径 | 90 mm |
| Front pitch / 前端螺距 | 32 mm |
| Rear pitch / 后端螺距 | 52 mm |
| Section shape / 截面形状 | parabolic blade, thicker root / 抛物线叶片，根部更厚 |
| Export format / 输出格式 | STEP / STL / CSV control points |

![Printed screw modules](../../展示/IMG_20260707_222910.jpg)

## Mechanical Packaging | 机械封装

The cabin is a folded sheet-metal structure with 3D-printed fairings and side flow blocks. Internal space is used for the motor system, battery, power electronics, controller, camera, and vibration motor.

机舱采用折弯钣金结构，并配合 3D 打印整流罩和侧向垫块。内部空间用于安装电机系统、电池、分电、控制器、相机和振动电机。

![Internal packaging](../../展示/IMG_20260707_222940.jpg)

Packaging considerations | 封装考虑：

- keep center of gravity near the geometric center | 尽量让重心接近几何中心
- leave access to couplings and screw shafts | 保留联轴器和螺杆轴维护空间
- use fairings to reduce drag in grain | 使用整流结构降低粮堆阻力
- protect internal electronics from dust and grain particles | 保护内部电子元件免受粉尘和颗粒影响
- use PTFE dry-film coating on external surfaces to reduce friction and meet food-contact considerations | 外表面使用 PTFE 干膜降低摩擦，并兼顾食品接触安全

## My Contribution | 我的贡献

- overall mechanical layout documentation | 整机机械布局整理
- screw propulsion concept exploration | 螺杆推进概念探索
- drivetrain path and component integration | 动力传输路径与部件集成
- SolidWorks assembly and manufacturability thinking | SolidWorks 装配与可制造性思考
- CadQuery/OpenCascade workflow for generating screw geometry | 使用 CadQuery/OpenCascade 生成螺杆几何
- prototype documentation and portfolio cleanup | 原型文档与作品集整理

Team and third-party work should be credited separately when this repository is published. Vendor models, COTS component CAD, and teammate-designed modules are intentionally not presented as my original work.

公开发布时应单独标注团队和第三方贡献。商品件模型、供应商 CAD 和队友设计模块不会被包装成我的原创。

## AI-Assisted CAD Workflow | AI 辅助 CAD 工作流

```text
Design requirement
-> parametric Python script
-> CadQuery / OpenCascade B-rep model
-> STEP export
-> SolidWorks import and assembly check
```

```text
设计需求
-> 参数化 Python 脚本
-> CadQuery / OpenCascade B-rep 实体
-> STEP 导出
-> SolidWorks 导入和装配检查
```

This is not a full CAD agent yet, but it is a practical first step toward AI-assisted mechanical design: using code and agent tools to produce reviewable CAD geometry instead of stopping at text suggestions.

这还不是完整 CAD Agent，但它是 AI 辅助机械设计的实际起点：用代码和 Agent 工具生成可审查的 CAD 几何，而不是停留在文字建议。

## What I Learned | 复盘

- A portfolio repository should not mirror a messy CAD development directory. | 作品集仓库不应该直接复制混乱的 CAD 开发目录。
- STEP, STL, drawings, diagrams, photos, and design notes are more useful for review than raw SolidWorks folders full of vendor references. | STEP、STL、图纸、示意图、照片和设计记录，比塞满商品件引用的原始 SW 文件夹更适合审查。
- In granular media, propulsion and packaging must be designed together. | 在颗粒介质中，推进和封装必须一起设计。
- AI-assisted CAD is most useful when it creates geometry that can return to the normal engineering workflow. | AI 辅助 CAD 最有价值的地方，是能生成可回到正常工程流程里的几何。

## Review Assets | 可审查资产

| Asset | Path |
| --- | --- |
| Main design notes / 主要设计说明 | `../../机械设计文档.txt` |
| Assembly diagram / 装配图 | `../../装配图.png` |
| Power transmission diagram / 动力传输图 | `../../T型动力传输方框图.png` |
| Prototype photos / 原型照片 | `../../展示/` |
| Screw generator / 螺杆生成器 | `../../grain_screw_concept/` |
| Generated STEP concept / 生成 STEP 概念件 | `../../grain_screw_concept/grain_screw_concept_v3.step` |

## Next Iterations | 后续迭代

- Add cleaner exploded views and annotated renders. | 添加更清晰的爆炸图和标注渲染。
- Export a minimal STEP assembly without vendor CAD clutter. | 导出不含商品件杂项的简化 STEP 装配。
- Add screw FDM tolerance variants, especially bore clearance and anti-rotation features. | 增加适配 FDM 的螺杆版本，尤其是孔隙和防转结构。
- Add short demo video or GIF once physical testing footage is available. | 有实测素材后补充短视频或 GIF。
- Separate original modules, teammate modules, and vendor components more explicitly. | 更清楚地区分原创模块、队友模块和商品件。

