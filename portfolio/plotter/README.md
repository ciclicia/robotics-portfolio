# Three-axis Pen Plotter | 三自由度抬笔绘图仪

**Positioning:** Personal robotics-system starter project<br>
**Reference design:** 大鱼DIY《雕绘仪 EP V3.0 全套资料》<br>
**Nature:** Reproduction from publicly shared design files and secondary application exploration

## Why It Matters | 启蒙意义

这是我第一次将机械结构、电控和程序协同贯通的机器人项目。目标不只是复现运动功能，也是在理解系统后，将其改造成能够把图纸、文字或路径信息转化为实体绘制结果的生产力工具。

## Reference Package | 参考资料

我使用的原始资料包标注为“大鱼DIY《雕绘仪 EP V3.0 全套资料》”，其中包含：

- 整机 Parasolid 模型
- 零件 STEP/STL 文件
- 采购清单
- `corexywifi.bin` 固件
- 原方案展示图片

当前资料包中未发现明确许可证或再分发条款。因此，本仓库只记录来源和个人实践过程，不重新上传原作者的 CAD、固件、采购清单或展示图片。若后续找到作者正式发布页和许可证，将在此补充原始链接与许可信息。

## What I Completed | 已完成

- 根据公开分享资料理解二维运动与抬笔机构的组成和工作方式。
- 独立完成资料梳理、零部件选型、采购、机械结构复现、加工装配和整机调试。
- 在复刻过程中首次实践机械、电控、固件和运动执行之间的接口协同。
- 建立从已有方案学习、复现、验证，再面向实际需求开展二次开发的工作方法。

## My Secondary Development | 个人二次开发

当前正在推进：

- 安装接口与转接结构设计
- 绘图范围和结构稳定性优化
- 不同执行工具适配
- 图纸、文字或路径信息到实体绘制的完整应用验证

二次改造尚未完成，因此不把计划中的功能写成已实现结果。

## Contribution Boundary | 贡献边界

| Category | Attribution |
|---|---|
| Original mechanism, source CAD and firmware | 大鱼DIY《雕绘仪 EP V3.0 全套资料》 |
| Reproduction, sourcing, fabrication, assembly and debugging | My work / 个人完成 |
| Adapter and interface redesign | My work in progress / 个人进行中 |
| Original package files | Not redistributed here / 本仓库不再分发 |

该项目的价值在于机器人系统实践与二次开发启蒙，不以原始机构原创性作为卖点。

## Evidence To Add | 待补材料

- 个人复刻实物照片和运行视频
- 转接结构修改前后对比
- 原作者正式发布页及许可证（找到后补充）
- 二次应用测试结果

## Physical Build and Application Exploration

| Assembled machine | Controller and wiring |
|---|---|
| ![Assembled CoreXY machine](assets/plotter-assembled-machine.jpg) | ![Controller and wiring](assets/plotter-controller-wiring.jpg) |
| Completed physical assembly of the CoreXY platform. | Motion-control board, drivers, wiring, and power integration during system debugging. |

| Laser-module adaptation | Engraving output |
|---|---|
| ![Laser-module adaptation](assets/plotter-laser-adaptation.jpg) | ![Laser engraving output](assets/plotter-laser-output.jpg) |
| Tool-head adaptation explored after the base machine was reproduced. | A physical output from the laser-module application exploration. |

These photos document a working physical system rather than a CAD-only reproduction. The laser-module work is recorded as an application exploration; it does not change the stated attribution of the original CoreXY mechanism and control package.

[Back to portfolio](../../README.md)
