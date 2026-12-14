# Lemon Review 2.0

把一门课的 PPT、历年卷、课本和作业整理成两份可以配着用的资料。保留原调用名 `$final-exam-question-bank`。

| 成品 | 怎么用 |
| --- | --- |
| 复习讲义 | 先看优先级及依据，再按章节学概念、方法、例题和易错点。每个重点都有配套题号。 |
| 题库（含解析） | 前半部分独立作答，后半部分核对推导、判分要点与讲义位置。区分真题、改编题和自编题。 |

## 使用

将整个 `final-exam-question-bank/` 文件夹放入客户端的 skills 目录。在课程目录中调用，例如：

> 用 $final-exam-question-bank 整理这门课。以本学期老师划的范围为准，对照课件、作业和往年 A/B 卷，给我一份复习讲义和一份带解析的题库，难度接近原卷。

也可以加上“开卷，按题干关键词快速定位”“闭卷，只剩两天，先练基础题”“按 PPT 页序完整重构”或“只审查已有题库，不改文件”。没有真题也能用，但不会推算历史频率。只提供往年卷时，结论限于可见试题。

[查看一段讲义与配套练习](final-exam-question-bank/references/example.md) · [查看整理与核验方法](final-exam-question-bank/references/workflow.md)

## 可选工具

以下命令从仓库根目录运行，使用 Python 3 标准库。脚本只负责检查，不会读取课件自动写讲义。

```sh
python final-exam-question-bank/scripts/check_pair.py 工作目录
python final-exam-question-bank/scripts/audit_exam_bank.py 题库目录 --strict
python -m unittest discover -s final-exam-question-bank/tests -v
```

第一条使用示例中的三份 CSV 检查讲义位置、重点练习、题号、答案及核验状态。0 表示关联检查通过，1 表示存在缺口或待核项，2 表示输入错误。内容是否正确仍须回查原资料并独立解题。

第二条用于 LaTeX。每题用单独一行 `% ID：ZL-01` 声明，答案引用写作“答案：ZL-01”。严格模式只对同文件重复声明返回 1，跨文件复用不报错。没有识别到声明也不代表检查通过。
