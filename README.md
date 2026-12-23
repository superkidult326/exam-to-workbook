![把历年试卷编成复习习题册](docs/science-cover-659a3163.png)

<p align="center">
  <a href="examples/science-sample.pdf"><b>翻看 5 页科学样册</b></a>　 · 　
  <a href="https://github.com/superkidult326/exam-to-workbook/archive/refs/heads/main.zip"><b>下载技能和示例</b></a>　 · 　
  <a href="docs/README.md">查看成品预览</a>
</p>

教材换了，往年的整套卷子里，哪些题还能用？

我在整理期末复习资料时，常常要从不同年级的试卷里找同一个知识点。比如复习显微镜，想把几年来考「调焦」的题放在一起，再单独练「视野中的移动方向」。最花时间的是逐题截图、找回配图，再把目录和答题卡里的题号一一对齐。

于是我把这套做法整理成了 **Exam to Workbook**，一款给老师用的 Codex 技能。你提供试卷和本学期的教学范围，Codex 负责读题、分类和确定裁剪位置，配套脚本按清单生成 A4 双面打印版 PDF。

## 一本习题册怎么用

**今天做知识点 02。** 孩子在目录里找到「双放大镜的摆放、调距与组装顺序」，顺着这一行往右看，两个「4」分别表示共 4 题、从第 4 页开始。

![目录和题目页对照图，红框标出布置作业用的知识点编号，蓝框标出题量、起始页码、本册题号和试卷出处](docs/science-topic-map.png)

翻到第 4 页，先找到蓝色标题里的 **02**，从 **005** 开始做。翻页还有一道 008，做完正好 4 题，对应第 3 页答题卡上的 005 至 008。

[翻开科学复习册前 5 页](examples/science-sample.pdf) · 目录保留了全册 61 个知识点和原页码。

## 安装与使用

**先安装一次。** [下载并解压项目](https://github.com/superkidult326/exam-to-workbook/archive/refs/heads/main.zip)，在 Codex 中打开解压后的文件夹，发送这段话。

```text
请帮我安装当前项目的 skills/exam-to-workbook。
检查 Python 依赖，运行 examples/demo.py，再用生成的 sample.json 制作一份习题册，打开给我看。
```

**再试试自己的卷子。** 新开对话，附上试卷 PDF 或扫描件。把下面的单元和知识点改成自己班上实际教过的内容。

```text
请用 $exam-to-workbook 把附件中的历年试卷整理成 A4 双面打印习题册。
按本学期的教学范围选题，可以跨年级找题。

第一单元《微小世界》——放大镜、显微镜的使用、细胞和微生物。
第二单元《工具与技术》——杠杆、斜面、滑轮和轮轴。

按具体知识点分类，每组给一个编号，保留题图和出处。
每个单元开头放答题卡，最后附原卷题号与本册题号对照表。
逐页检查漏题、重复和裁剪错误，列出缺页与需要我确认的题目。
```

## 裁题时，哪些地方容易出错？

| 遇到的情况 | 整理方式 |
| --- | --- |
| 一道连线题有三个小题号 | 左右两列整组保留，答题卡标注“在原题作答”。 |
| 题干写着“根据上图”，图在前一页 | 把共用材料放到对应题目前，分到别组时补齐图片。 |
| 原卷所属年级与现教材不同 | 按实际考查内容归类，在题目上方保留原卷年级和学年。 |
| 后来又补了几页试卷 | 更新题目清单，重新生成目录、连续题号、答题卡和索引。 |

扫描件清晰度会影响识别。印刷前请对照原卷复核图表、共用题干和待确认项目。公开演示请使用可分享的材料。

## 我用它整理的六年级科学复习册

这本复习册把 212 道题分成 4 个单元、61 个知识点。比如复习《计量时间》时，孩子可以直接找到「水位与流速」这一组，集中练习读图和推算接水时间。

<p align="center">
  <img src="docs/science.png" width="490" alt="小红书封面，展示科学复习册的目录和计量时间练习页">
</p>

<details>
<summary><b>在本地运行排版脚本</b></summary>

在仓库根目录使用 Python 3.10 或更高版本，建议使用独立环境。

```sh
python -m pip install -r skills/exam-to-workbook/scripts/requirements.txt
python examples/demo.py
python skills/exam-to-workbook/scripts/build.py sample.json preview.pdf
```

示例生成两页自编试卷和一份配套清单。脚本读取清单中的坐标进行裁图，输出文件名需使用新名称。处理自己的试卷时，先由 Codex 建立并核对清单。详见[字段说明和复核流程](skills/exam-to-workbook/SKILL.md)。

</details>

---

[小红书 **@孩孩小师**](https://www.xiaohongshu.com/user/profile/692581fc000000003702a719) · [孩孩小师的教师工具箱](https://github.com/superkidult326/teacher-toolbox) · [看看语音登分](https://github.com/superkidult326/voice-gradebook)
