# PaperDraw

English | [简体中文](README.zh-CN.md)

PaperDraw is a harness for drawing the figures and tables of research papers, operated by agents such as Claude Code and Codex. It covers Figure 1, experiment figures, experiment tables and the appendix of LaTeX papers. Several models draw the same figure independently, a human picks one, and the pick is refined, proofread and installed in the paper.

![Figure 1 of Attention Is All You Need, redrawn with PaperDraw](docs/attention-figure-1.png)

*Example: Figure 1 of [Attention Is All You Need](https://arxiv.org/abs/1706.03762), redrawn from its LaTeX source. The figure was picked from four first versions and received one proofreading and one small revision.*

## Core design

1. **The main conversation organizes.** It communicates with the author of the paper, assigns tasks, shows the pictures and passes on remarks; the drawing itself is done elsewhere. The figures of a paper often take many rounds of revision, and a lean context helps the main conversation understand the author's requirements accurately throughout.
2. **Each call has a lean context.** Planning, drawing, proofreading and installation are carried out by independent calls, and each call receives only the material its task requires. The artist of a Figure 1 receives the body of the paper, the guide for Figure 1, the reference figures and the author's remarks on the figure.
3. **Several artists draw independently.** Four artists draw Figure 1 in parallel. Each takes one reference figure as its main object of study and decides content and composition independently. The artists can come from different model families, which gives the first versions distinct compositions, colours and styles.
4. **Reference figures set the standard.** Depth of colour, density of layout and refinement of detail are difficult to convey in words alone; reference figures convey them directly. Figure 1 has four references, each with comments on its strengths and on points to observe while drawing. Artists learn the standard and the technique from them and design their own composition. Experiment figures and tables are designed freely from the conclusion and the data, without references.
5. **Aesthetic preferences are part of the instructions.** The guides condense the preferences that the author of this project has accumulated over a long period of making figures. They cover colour, typefaces, icons, information density and the AI habits to avoid. Users can adapt them to their own taste.
6. **Aesthetic judgement belongs to a human.** The main conversation shows all first versions; the author compares them side by side and decides which to keep and how to revise it. One proofreading follows the pick and covers factual and technical errors.
7. **Experiment figures and tables are planned as a set.** The experiment displays of the main text are planned together and then drawn in parallel. Each presents one conclusion and uses the most detailed data available. Chart types, column widths and colours are settled together in the plan, so that chart types do not recur in the main text.
8. **Remarks keep their original meaning.** The author's remarks reach the artist as they were meant, and the artist decides on the revision in view of the whole picture. Converting remarks into numbers or fixed rules restricts the artist's design and should be avoided.

## Workflow

| step | content |
|---|---|
| Draw Figure 1 | Four artists read the body of the paper, decide content and composition, draw at the printed size and revise repeatedly against the printed result |
| Pick | The author views the four pictures side by side and picks one |
| Plan | The conclusion, data, chart type, width and colours of the other displays in the main text are settled |
| Draw the other displays | Two artists draw each display; for an experiment figure, each uses one of the two planned chart types |
| Refine | The original artist revises according to the author's remarks; for an overall improvement, three more artists join, with emphasis on colour, visual layers and detail respectively |
| Proofread | Two models and a script check the picture against the paper and the data, and the original artist corrects the confirmed errors |
| Install | The display, its caption and the command that rebuilds it are installed in the LaTeX source, and the author views the compiled page |
| Appendix | Displays of the appendix are kept simple, drawn once each and installed together |

Displays are drawn as web pages, Python scripts or LaTeX tables. Figures are exported as vector PDFs with embedded fonts.

## Installation

PaperDraw supports macOS, Linux and WSL. It requires Python 3.10 or later, Chrome or Chromium, and `tectonic` or `latexmk`.

```bash
git clone https://github.com/xzx34/PaperDraw
```

Instruct the agent:

> Read INSTALL.md in PaperDraw and complete the installation.

The workflow and the guides are fixed. During the installation, the agent writes the model interface for the local environment and tests it. Interfaces for Claude Code and Codex are built in and support subscription accounts and API keys; interfaces for other models follow the same format. One model family is sufficient to run PaperDraw. Two are recommended for greater variety among the first versions.

## Usage

> Use PaperDraw to draw Figure 1 for the paper in /path/to/paper.

- **Preparing the paper**: The artists draw their material from the paper and its data. Begin once the method and the main results are largely complete.
- **Permission**: The artists need to read the manuscript and the data. Before the first call, the agent lists the model services in use and asks the author for permission.
- **Reference consumption**: The four first versions of the example took 4 to 20 minutes each, with about 200,000 output tokens and 8.7 million input tokens in total (including context read repeatedly).

## Adapting the aesthetic preferences

| to adapt | edit |
|---|---|
| Visual requirements and prohibitions for each kind of display | the four guides in [`kinds/`](kinds) |
| Reference figures for Figure 1 and their comments | [`kinds/first-figure/pool/`](kinds/first-figure/pool) and [`kinds/first-figure/guide.md`](kinds/first-figure/guide.md) |
| Planning principles for experiment figures and tables | [`roles/planner.md`](roles/planner.md) |
| General standards followed by the main conversation | [`STANDARDS.md`](STANDARDS.md) |
| Requirements of a single paper | `figures/author.md` in the folder of the paper |

Begin by replacing the reference figures and rewriting their comments: choose figures from papers you admire, and state their strengths and the points to observe in concrete terms.

## Acknowledgements

The reference figures for Figure 1 come from the following four papers. We thank the authors for their excellent work:

- [TrustGen: A Platform of Dynamic Benchmarking on the Trustworthiness of Generative Foundation Models](https://openreview.net/forum?id=Fcf5fLmaeG), Yue Huang et al., ICLR 2026
- [NARRA-Gym for Evaluating Interactive Narrative Agents](https://arxiv.org/abs/2605.08503), Yue Huang et al.
- [SkillGen: Verified Inference-Time Agent Skill Synthesis](https://arxiv.org/abs/2605.10999), Yuchen Ma, Yue Huang et al.
- [Synthetic Interaction Data for Scalable Personalization in Large Language Models](https://arxiv.org/abs/2602.12394), Yuchen Ma, Yue Huang et al.

## Licence

PaperDraw is released under the Apache License 2.0. The fonts in `fonts/` are under the SIL Open Font License 1.1, and the dependency PyMuPDF is under the AGPL. The first two reference figures are included under CC BY 4.0; the other two are fetched from arXiv during the installation. [Detailed sources](kinds/first-figure/pool/README.md) are listed separately.
