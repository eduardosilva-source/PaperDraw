# PaperDraw

[English](README.md) | 简体中文

PaperDraw 是一套绘制论文图表的 harness，供 Claude Code、Codex 等 agent 使用，适用于 LaTeX 论文的首图、实验图、实验表格和附录图表。多个模型独立绘制同一张图，人类从中选定一张，选定的图经过打磨和校对后装入论文。

![用 PaperDraw 为 Attention Is All You Need 重新绘制的首图](docs/attention-figure-1.png)

*示例：根据 [Attention Is All You Need](https://arxiv.org/abs/1706.03762) 的 LaTeX 源文件重新绘制的首图。该图从四个初稿中选出，经过一次校对和一次小幅修改。*

## 核心设计

1. **主对话负责组织**：主对话与论文作者交流，分派任务，展示图片，传达意见，不承担直接作图的工作。论文图表往往需要多轮修改，精简的上下文有助于主对话在整个过程中准确理解作者的要求。
2. **单次调用的上下文保持精简**：规划、绘图、校对和安装由独立的调用完成，每次调用只提供当前任务所需的材料。首图画手的材料包括论文正文、首图说明、参考图，以及作者对该图的意见。
3. **多个画手独立绘制**：首图由四个画手同时绘制，各自以一张参考图为主要学习对象，独立确定内容和构图。画手可以来自不同的模型家族，使初稿在构图、配色和风格上拉开差异。
4. **参考图确立水准**：配色层次、排版疏密和细节的精致程度难以仅凭文字说明，参考图可以直观地传达这些要求。首图配有四张参考图，每张附有评语，指出长处和绘制时的注意事项。画手学习参考图的水准和手法，自行设计构图。实验图和表格根据结论和数据自由设计，不设参考图。
5. **审美偏好写入说明**：绘制说明凝聚了本项目作者在长期作图中积累的美术偏好，涵盖配色、字体、图标、信息密度，以及需要避免的 AI 习惯。使用者可以根据自己的审美调整这些内容。
6. **人类负责审美判断**：主对话展示全部初稿，由作者并排比较，决定图片的取舍和修改方向。选定之后进行一次校对，检查事实错误和技术错误。
7. **实验图表统一规划**：正文的实验图表先整体规划，再同时绘制。每张图表达一个结论，使用现有数据中最详细的部分。图表类型、单双栏宽度和配色在规划时统一确定，避免正文出现重复的图表类型。
8. **意见按原意传达**：作者的意见按原意交给画手，由画手结合整体画面决定修改方式。将意见转换为数值或固定规则会限制画手的设计空间，应当避免。

## 工作流程

| 步骤 | 内容 |
|---|---|
| 绘制首图 | 四个画手阅读论文正文，确定内容和构图，按印刷尺寸绘制，并根据打印效果反复修改 |
| 选定 | 作者并排查看四张图，选定一张 |
| 规划 | 确定正文其余图表的结论、数据、图表类型、宽度和配色 |
| 绘制其余图表 | 每张图表由两个画手绘制，实验图的两个画手分别采用一种规划的图表类型 |
| 打磨 | 原画手根据作者的意见修改；需要整体提升时，增加三个画手，分别侧重配色、层次和细节 |
| 校对 | 两个模型和一个脚本对照论文和数据检查，原画手修正确认的错误 |
| 安装 | 将图表、图注和重新生成图表的命令装入 LaTeX 源文件，作者查看编译后的页面 |
| 附录 | 附录图表从简，每张绘制一次，统一安装 |

图表以网页、Python 脚本或 LaTeX 表格的形式绘制，图片输出为嵌入字体的矢量 PDF。

## 安装

支持 macOS、Linux 和 WSL，需要 Python 3.10 及以上版本、Chrome 或 Chromium，以及 `tectonic` 或 `latexmk`。

```bash
git clone https://github.com/xzx34/PaperDraw
```

向 agent 发出指令：

> 阅读 PaperDraw 中的 INSTALL.md，完成安装。

工作流程和绘制说明已经固定，agent 在安装时根据本机环境编写模型接口并完成测试。仓库内置 Claude Code 和 Codex 的接口，支持订阅账号和 API key，其他模型按照相同的格式编写接口。一个模型家族即可运行，建议使用两个，以增加初稿之间的差异。

## 使用

> 使用 PaperDraw，为 /path/to/paper 中的论文绘制首图。

- **论文准备**：画手从论文和数据中取材，建议在方法和主要结果基本完整后开始绘制。
- **资料授权**：画手需要读取稿件和数据。首次调用前，agent 列出所用的模型服务，并征求作者同意。
- **用量参考**：示例中的四个初稿各用时 4 至 20 分钟，共输出约 20 万 token，输入约 870 万 token（含重复读取的上下文）。

## 调整审美偏好

| 调整内容 | 修改位置 |
|---|---|
| 各类图表的视觉要求和禁止事项 | [`kinds/`](kinds) 中的四份说明 |
| 首图的参考图和评语 | [`kinds/first-figure/pool/`](kinds/first-figure/pool) 和 [`kinds/first-figure/guide.md`](kinds/first-figure/guide.md) |
| 实验图表的规划原则 | [`roles/planner.md`](roles/planner.md) |
| 主对话遵循的总体标准 | [`STANDARDS.md`](STANDARDS.md) |
| 单篇论文的要求 | 论文目录下的 `figures/author.md` |

建议首先更换参考图并重写评语：选用自己欣赏的论文插图，具体写明长处和注意事项。

## 致谢

首图的参考图来自以下四篇论文，感谢作者们的出色工作：

- [TrustGen: A Platform of Dynamic Benchmarking on the Trustworthiness of Generative Foundation Models](https://openreview.net/forum?id=Fcf5fLmaeG)，Yue Huang 等，ICLR 2026
- [NARRA-Gym for Evaluating Interactive Narrative Agents](https://arxiv.org/abs/2605.08503)，Yue Huang 等
- [SkillGen: Verified Inference-Time Agent Skill Synthesis](https://arxiv.org/abs/2605.10999)，Yuchen Ma、Yue Huang 等
- [Synthetic Interaction Data for Scalable Personalization in Large Language Models](https://arxiv.org/abs/2602.12394)，Yuchen Ma、Yue Huang 等

## 许可

本项目采用 Apache License 2.0，`fonts/` 中的字体采用 SIL Open Font License 1.1，依赖项 PyMuPDF 采用 AGPL。前两张参考图依据 CC BY 4.0 收录，后两张在安装时从 arXiv 获取，[详细出处](kinds/first-figure/pool/README.md)单独列出。
