# 把试卷编成复习习题册

一款面向教师的 Codex 技能。把往年试卷和本学期教学范围交给 Codex，让它逐题裁剪、按知识点分类，制作适合双面打印的 A4 习题册。

[查看自编样册](examples/workbook.pdf) · [阅读技能说明](skills/exam-to-workbook/SKILL.md)

### 如何使用

下载仓库并解压，把解压后的文件夹交给 Codex，发送下面这句话。

> 请帮我安装这个文件夹里的 skills/exam-to-workbook，检查 Python 依赖，然后运行自编示例。

新开一个对话，附上试卷和教学计划，按需要替换下面的单元。

> 用 $exam-to-workbook 把附件里的期末卷按《微小世界》《工具与技术》整理成 A4 双面打印习题册。按知识点细分，保留题图和原题出处，连线题整组保留。每个单元开头放答题卡，最后列出各卷题号对照。请检查漏题和裁剪错误，说明哪些题没有收录。

### 这套技能怎样分工

Codex 负责读卷、判断题目边界、归类和复核。Python 脚本依据它制作的清单裁图、分页并生成 PDF。扫描件需逐页辨认，尤其要检查共用题图、跨页材料和配对题。教师可在印刷前对照原卷复核。

### 本地运行示例

在仓库根目录使用 Python 3.10 或更高版本，在独立环境中执行以下命令。示例用两页自编数学题演示 12 道练习的编排。

```sh
python -m pip install -r skills/exam-to-workbook/scripts/requirements.txt
python examples/demo.py
python skills/exam-to-workbook/scripts/build.py sample.json preview.pdf
```

打开 preview.pdf 查看结果。再次运行时请换一个输出文件名。真实试卷、题目清单和学生资料请保存在个人工作目录。
