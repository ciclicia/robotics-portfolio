# 玉米粮仓用空心塑料阿基米德螺杆概念件

本目录用于辅助设计一根套在 `8 mm` 钢轴外的空心塑料阿基米德螺杆。零件用于玉米粮仓内部直线运动，转弯时会承受弯矩。当前主力版本 v3 采用**非变径**（全程 `90 mm`）、**保留变螺距**、**抛物线叶片截面**（根部厚外侧薄）。早期 v2 为变径版本（34→60 mm），保留作对比。

当前项目重点是快速生成可导入 SolidWorks 的概念几何，方便后续检查空间、改参数、加防转结构和做 FDM 试制。

## 当前交付物

| 文件 | 用途 |
| --- | --- |
| `grain_screw_concept_v3.step` | **当前推荐** STEP 实体模型 — 非变径 90 mm、抛物线叶片截面 |
| `grain_screw_concept_v3.stl` | v3 预览网格 |
| `helix_control_points_v3.csv` | v3 螺旋控制点表（含根部/尖部厚度） |
| `grain_screw_concept_v2.step` | 历史变径版本（34→60 mm），保留作对比 |
| `grain_screw_concept_v2.stl` | v2 预览网格 |
| `helix_control_points_v2.csv` | v2 控制点表 |
| `generate_grain_screw_step.py` | 主生成脚本，使用 CadQuery / OpenCascade |
| `archimedes_grain_screw.scad` | OpenSCAD 参数化参考源文件，不是当前主流程 |
| `generate_grain_screw_stl.py` | 早期纯 Python STL 生成器，仅作历史/应急预览 |
| `grain_screw_concept_v1.stl` | 早期预览模型，已不推荐继续使用 |
| `_cadquery_deps/` | Windows 本地 CadQuery 依赖目录（Linux 下使用系统 pip 安装） |

## 推荐工作流

1. 修改 `generate_grain_screw_step.py` 顶部的 `Params` 参数。
2. 在本目录运行：

**Windows：**
```powershell
python .\generate_grain_screw_step.py
```

**Linux (WSL)：**
```bash
source ~/venv/bin/activate && python generate_grain_screw_step.py
```

3. 脚本会重新生成：

```text
grain_screw_concept_v3.step
grain_screw_concept_v3.stl
helix_control_points_v3.csv
```

4. 将 `grain_screw_concept_v3.step` 导入 SolidWorks。
5. 需要检查螺距/厚度时，打开 `helix_control_points_v3.csv`，不要只靠目测。

## 当前主要参数

| 参数 | 当前值 |
| --- | ---: |
| 总长 | `160 mm` |
| 钢轴直径 | `8 mm` |
| 塑料内孔 | `8 mm` |
| 套管外径 | `20 mm` |
| 螺旋外径（全程） | `90 mm` |
| 变螺距导入长度 | `48 mm` |
| 前端螺距 | `32 mm` |
| 后端螺距 | `52 mm` |
| 前端叶片根部厚度 | `16 mm` |
| 后端叶片根部厚度 | `20 mm` |
| 叶片尖端厚度（全程） | `16 mm` |
| 叶片截面形状 | 抛物线（根部厚→外侧薄） |
| 叶片嵌入套管深度 | `1.6 mm` |
| 前端鼻锥长度 | `16 mm` |
| 后端倒角长度 | `5 mm` |
| 螺旋截面数 | `200` |

## 几何说明

- 中心是空心塑料套管，套在 `8 mm` 钢轴外，当前内孔为 `8 mm`。
- 前端有短鼻锥，减少进入粮堆时的钝头阻力。
- 螺旋外径固定 `90 mm`（非变径），整个长度上外径一致。
- 螺距从前端 `32 mm` 过渡到后端 `52 mm`（保留变距）。
- 叶片截面为抛物线，根部厚（`16→20 mm`）、外侧 `16 mm`，从根部到尖端平方递减。
- 叶片根部嵌入套管 `1.6 mm` 后布尔融合，根部半径 `8.4 mm`、套管半径 `10 mm`。
- 最终模型裁剪到 `Z = 0..160 mm`，导出后会重新读入 STEP 并验证有效性。

## 已知设计取舍

- STEP 是 B-rep 实体，可在 SW 中继续切孔、倒角、分割、布尔，但不会保留 SW 原生“螺旋线/扫描”特征树。
- 目前未加入叶片根部圆角。实际 FDM 打印或注塑前，建议在 SW 或脚本中增加根部圆角/过渡。
- 当前内孔 `8 mm` 为精密配合尺寸；若 FDM 打印后要直接套钢轴，建议根据打印机精度适当放大（如 `8.3-8.5 mm`），再钻/铰或用胶接/销钉定位。
- 当前没有防转结构。后续需要补充销钉孔、D 形孔、键槽、热熔嵌件或夹持式半壳结构。
- 该模型尚未做弯曲、扭矩、磨损、粮粒损伤或打印强度校核。

## FDM 打印建议

- 第一轮建议普通 PETG，而不是直接 PETG-CF。
- 推荐轴线竖直打印，即 `160 mm` 长度方向沿 Z 轴。
- 竖直打印有利于中心孔直线度和螺旋表面质量，但 Z 向层间强度较弱；本设计假定主要弯曲载荷由内部 `8 mm` 钢轴承担。
- PETG-CF 可提升刚性和尺寸稳定性，但通常更脆、喷嘴磨损大、层间结合未必更好。若普通 PETG 叶片偏软或磨损快，再考虑 PETG-CF。
- 建议使用 `0.6 mm` 喷嘴、较高外墙数、较高打印温度、低风扇，并充分烘干材料。

## 后续优先事项

1. 增加钢轴防转连接：优先考虑径向销钉孔或 D 形孔（适配 `8 mm` 轴）。
2. 增加叶片根部圆角，降低根部开裂风险。
3. 按 FDM 工艺调整内孔到 `8.3-8.5 mm`。
4. 评估是否改成两半式夹持结构，便于打印、装配和更换。
5. 根据实际粮仓运动机构，校核转弯弯矩和扭矩传递。
6. 若确定量产方式，再区分 FDM 版、机加工/注塑版参数。
