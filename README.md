# 设计检查工具：使用启发式评价方法对 Screen2Vec 描述的 UI 设计进行检查

## 项目简介

本项目是一个面向课程作业的轻量级原型系统。系统接收 **Screen2Vec 风格的 UI 描述文本**，基于启发式可用性原则进行规则匹配与分析，输出结构化的设计检查结果，帮助团队快速完成一次基础 UI 设计检查。

当前版本聚焦于：

- 统一输入模板
- 启发式规则库管理
- 文本规则匹配分析
- 结构化结果输出
- Sprint 任务管理与过程记录
- 验收检查与展示摘要生成

本项目与课程中的三次个人作业保持一致：

- **作业2**：商业画布、MVP、用户故事、Backlog
- **作业3（Sprint 1）**：最小闭环（2条样例 + 3条规则 + 结构化输出）
- **作业4（Sprint 2）**：规则扩展到 6 条、样例扩展到 4 条、统一输出格式、Daily Scrum 与评审整理

---

## 团队分工

### 1. 刘颜硕 —— 项目经理 / PO
负责项目统筹、Backlog 维护、Sprint 任务拆解、优先级排序、展示整合。

对应代码文件：
- `src/backlog_manager.py`
- `src/sprint1_task_manager.py`

### 2. 张晨达 —— 需求分析与验收负责人
负责输入模板设计、样例文本整理、验收标准定义与验证。

对应代码文件：
- `src/input_template_manager.py`
- `src/acceptance_validator.py`

### 3. 王俊淇 —— 技术方案与 Tech Lead
负责规则驱动分析引擎、最小 Demo、结构化输出与最终技术合并。

对应代码文件：
- `src/ui_analysis_engine.py`

### 4. 孙渤轩 —— 规则设计、竞品、测试与展示负责人
负责启发式规则整理、规则信号映射、批量测试和展示摘要。

对应代码文件：
- `src/heuristic_rule_library_v1.py`
- `src/rule_test_reporter.py`

### 5. 解开航 —— Scrum Master / 资源整合与流程改进负责人
负责 Sprint 流程跟踪、Daily Scrum 记录、回顾纪要和流程改进。

对应代码文件：
- `src/scrum_tracker.py`

---

## 目录结构

```text
ui_design_checker_project/
├─ README.md
├─ requirements.txt
├─ src/
│  ├─ backlog_manager.py
│  ├─ sprint1_task_manager.py
│  ├─ input_template_manager.py
│  ├─ heuristic_rule_library_v1.py
│  ├─ ui_analysis_engine.py
│  ├─ acceptance_validator.py
│  ├─ scrum_tracker.py
│  └─ rule_test_reporter.py
├─ scripts/
│  ├─ run_demo.py
│  ├─ run_acceptance.py
│  ├─ run_backlog.py
│  ├─ run_sprint1_tasks.py
│  ├─ run_scrum_tracker.py
│  └─ run_rule_report.py
├─ data/
│  └─ project_overview.md
└─ outputs/
```

---

## 运行环境

- Python 3.10+
- 标准库即可运行，无第三方依赖

安装依赖：

```bash
pip install -r requirements.txt
```

---

## 快速开始

### 1. 运行最小分析 Demo

```bash
python scripts/run_demo.py
```

功能：
- 加载 4 条样例输入
- 调用 6 条启发式规则
- 输出结构化问题结果

### 2. 运行验收检查

```bash
python scripts/run_acceptance.py
```

功能：
- 检查输入字段是否完整
- 检查输出结构是否包含 `problem / rule / severity / suggestion`
- 对照预期规则进行基础验证

### 3. 查看 Product Backlog

```bash
python scripts/run_backlog.py
```

### 4. 查看 Sprint 1 任务拆解

```bash
python scripts/run_sprint1_tasks.py
```

### 5. 查看 Daily Scrum 与 Sprint 回顾记录

```bash
python scripts/run_scrum_tracker.py
```

### 6. 生成规则测试与展示摘要

```bash
python scripts/run_rule_report.py
```

---

## 项目核心用户故事

### Sprint 1 最高优先级用户故事
作为一名设计评审者，我希望输入一段由 Screen2Vec 生成的 UI 描述文本，系统能够依据启发式评价规则，自动输出结构化的“问题点、对应规则、修改建议”，从而快速完成一次基础 UI 设计检查。

### Sprint 2 核心用户故事
作为一名设计评审者，我希望系统在输入 Screen2Vec 生成的 UI 描述文本后，能够基于更完整的启发式规则库输出结构化的“问题点、对应规则、严重程度、修改建议”，从而形成更稳定、可展示、可复用的基础 UI 设计检查结果。

---

## 当前实现范围

### 已实现
- Sprint 1：2 条样例 + 3 条规则 + 三字段输出
- Sprint 2：4 条样例 + 6 条规则 + 四字段输出
- Backlog 管理
- Sprint 任务管理
- Daily Scrum 记录与回顾
- 验收校验
- 展示摘要导出

### 暂不实现
- 真实截图视觉识别
- 完整 Web 系统
- 用户账号和数据库
- 模型训练和复杂评分机制

---

## 建议如何在作业中引用代码

如果需要将代码分配到个人作业中，可按下列方式引用：

- **作业2**：重点引用 `backlog_manager.py`、`input_template_manager.py` 中的结构设计思路
- **作业3**：重点引用 `sprint1_task_manager.py`、`heuristic_rule_library_v1.py`、`ui_analysis_engine.py`
- **作业4**：重点引用 `scrum_tracker.py`、`acceptance_validator.py`、`rule_test_reporter.py`

---

## 说明

本项目是课程原型工程，目标是支撑作业提交、课堂展示与团队分工说明，因此在设计上优先考虑：

- 模块职责清晰
- 结果结构统一
- 过程材料可展示
- 代码易于解释与复用
