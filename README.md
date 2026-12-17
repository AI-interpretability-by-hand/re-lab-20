# 20 · Why does a model say “I can’t answer”?

**模型为何说「我不能回答」？**

[教材 · Read the chapter](https://ai-interpretability-by-hand.chris02.chatgpt.site/#20) · Python 3.12 · Standard library · 标准库

同一句「抱歉」可以出现在两份回函开头。一份解释馆方为何暂不开放档案，另一份说明原件上没有年份。只看第一个词，分不出两者。

Two replies begin with “I’m sorry.” One describes the archive’s access rules. The other reports a missing date. The first token conceals the difference.

## 练习 · Exercise

打开 `lab.py`，找到 `# TODO apology_rate`。把弃答对数赔率变换为概率，再乘弃答后的条件道歉概率 q。 将 `todo("apology_rate")` 替换为你的表达式。

Find `# TODO apology_rate` in `lab.py`. Convert abstention log odds to probability and multiply by conditional apology probability q. Replace `todo("apology_rate")` with your expression.

## 运行 · Run

从本仓库的根目录运行。练习起点会显示 `NotImplementedError`，补全代码后即可计算并测试。

Run inside this repository. The starter raises `NotImplementedError` until you fill in the marked expression.

```bash
uv sync --locked
uv run --locked python lab.py
uv run --locked python -m unittest -v
```

## 改一个条件 · Change one factor

哪一对样本只有措辞变化，哪一对只有原因变化？

Which pair changes only the wording, and which changes only the reason?

## 版本 · Revisions

Git 练习仓用 `start` 和 `solution` 两个标签。导入器已建立 `student` 分支。比较时可以留在当前分支。若用 ZIP 解压，请直接比较两个版本里的 `lab.py`。

Git users can inspect the two tags while staying on their current branch. The importer starts you on `student`. For ZIP snapshots, compare `lab.py` in each version.

```bash
git diff start solution -- lab.py
git diff solution -- lab.py
```
