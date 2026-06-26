# Lemon-Review

Lemon-Review 是一个用于整理期末复习题库的 Codex/Claude Skill 项目。

它面向课程期末复习材料比较分散的场景：往年卷、答案文档、课件 PDF/PPT、扫描题、已有 LaTeX 草稿和人工校对记录混在一起时，用统一流程整理成可追踪、可编译、可检查的题库讲义。

## 适用场景

- 从往年试卷、课件和复习资料中整理题库
- 按模块建立考点覆盖表
- 为题目和答案分配稳定编号
- 标记题目来源、考点和核对状态
- 生成 LaTeX/PDF 复习讲义
- 检查 XeLaTeX 编译日志、中文缺字、预览页和题库完整性

## 项目内容

```text
final-exam-question-bank/
├── SKILL.md                 # Skill 主说明
├── agents/openai.yaml       # Codex UI 元数据
├── references/workflow.md   # 题库整理工作流
└── scripts/audit_exam_bank.py
```

## 使用方式

将 `final-exam-question-bank/` 放入 Codex 或 Claude 可识别的 skills 目录后，在整理期末复习题库时调用：

```text
Use $final-exam-question-bank to turn course PDFs, PPTs, scans, and past papers into a source-tracked final exam question bank.
```

也可以直接使用审计脚本检查已有题库目录：

```bash
python final-exam-question-bank/scripts/audit_exam_bank.py /path/to/question-bank
```

脚本会输出 `.tex` 文件数量、PDF 和预览图数量、章节和题目数量、题号覆盖情况、来源/状态标记，以及 LaTeX 日志中的常见问题。

## 设计目标

这个项目不追求复杂平台化，只保留复习题库整理中最容易反复出错的几件事：

- 先做考点覆盖，再扩充题目
- 题目和答案用稳定 ID 对齐
- 保留来源和核对状态
- 编译后检查日志和预览页
- 用一个源文件维护刷题版和答案版，避免内容漂移
