# AI CAD Agent Experiments | AI CAD Agent 实验

> Early exploration page. This connects your mechanical background with Python, LLM tools, and parametric CAD generation.
>
> 早期探索页。该方向连接你的机械背景、Python、LLM 工具和参数化 CAD 生成。

## Summary | 项目概述

This page documents experiments in using AI tools to support mechanical design and manufacturing workflows. The current grain screw generator is the strongest concrete example: requirements were translated into a parametric script, exported as STEP, and brought back into SolidWorks.

本页记录用 AI 工具辅助机械设计和制造流程的实验。目前粮仓螺杆生成器是最具体的例子：把需求转成参数化脚本，导出 STEP，再回到 SolidWorks 中检查和装配。

## Current Example | 当前例子

[Grain screw generator notes](../granary-inspection-robot/grain_screw_concept/README.md)

[粮仓螺杆生成器说明](../granary-inspection-robot/grain_screw_concept/README.md)

Workflow:

流程：

```text
Requirement
-> parameter table
-> Python / CadQuery generation
-> STEP / STL / CSV export
-> SolidWorks import
-> design review
```

```text
需求
-> 参数表
-> Python / CadQuery 生成
-> STEP / STL / CSV 输出
-> SolidWorks 导入
-> 设计检查
```

## Why This Matters | 为什么重要

Pure chatbots are not enough for physical products. The useful direction is an agent that can generate geometry, manufacturing notes, BOM drafts, tolerance reminders, and reviewable engineering artifacts.

纯聊天机器人不足以支撑实体产品。真正有价值的方向是：Agent 能生成几何、工艺建议、BOM 草稿、公差提醒和可审查的工程产物。

## Next Experiments | 后续实验

- Natural language -> CAD parameter JSON | 自然语言 -> CAD 参数 JSON
- CAD parameter JSON -> FreeCAD / CadQuery model | CAD 参数 JSON -> FreeCAD / CadQuery 模型
- Design report generation | 设计报告生成
- Manufacturing and DFM checklist | 制造与 DFM 检查清单
- GitHub demo with minimal dependencies | 低依赖 GitHub 演示

