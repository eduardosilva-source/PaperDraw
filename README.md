# FigAtelier

**Several model artists draw the figure. You pick one by eye.**

Ask one model for the Figure 1 of your paper and you get a tidy picture that looks machine-made. Ask it to improve the picture and it polishes the same composition. FigAtelier works like an
atelier: several artists at work, one eye that chooses. It runs with your own coding agent and your own models.

1. **Four artists draw in parallel.** Each reads your paper and studies another reference figure. None sees the others' work.
2. **You pick one**, side by side, without reading a plan or a report.
3. **The rest of the paper is planned as a set**: one conclusion for each figure, the most detailed data you have, no chart type twice, one-column and two-column figures mixed, one palette.
4. **Your remarks go to the artists in your words.** The pick is refined in versions that differ in colour, in visual structure and in detail.
5. **The pick is proofread** against the paper and the data, then installed in your LaTeX source with a command that rebuilds it.

![A new Figure 1 for "Attention Is All You Need", drawn with this harness](docs/attention-figure-1.png)

*A new Figure 1 for [Attention Is All You Need](https://arxiv.org/abs/1706.03762), drawn from its LaTeX source. One of four first versions, after the proofreading and one small correction. It is an example of this harness and not a figure of that
paper or its authors.*

It covers Figure 1, experiment figures, tables and the appendix. Figures are drawn as web pages or Python scripts at their printed size and end as vector PDFs with embedded fonts.

## Install

```bash
git clone https://github.com/xzx34/FigAtelier
```

Then tell your coding agent (Claude Code, Codex or similar):

> Install the harness in FigAtelier: read INSTALL.md and follow it.

The procedure and the instructions are fixed. What your agent does is connect them to the models you have: it writes one small file that says how a model is called on your machine, and tests it. Interfaces for **Claude Code** and
**Codex** are included, each on a subscription or an API key; for other models the agent writes one of the same shape.

You need Python 3.10 or later, Chrome or Chromium, and `tectonic` or `latexmk`, on macOS, Linux or WSL.

## Use

> Use FigAtelier. Draw Figure 1 for my paper in /path/to/paper.

Give it a real paper. The artists take everything they draw from the text and the data; a thin draft gives a thin figure. Four artists that look at their own pictures and revise them use many tokens, so consider this before you
run it on a paid API.

## Make it yours

| to change | edit |
|---|---|
| what figures should look like | [STANDARDS.md](STANDARDS.md) and the guides in `kinds/` |
| the reference figures for Figure 1 | [kinds/first-figure/pool](kinds/first-figure/pool) and the table in [its guide](kinds/first-figure/guide.md) |
| how the figures of a paper are planned | [roles/planner.md](roles/planner.md) |
| wishes for one paper or one figure | `figures/author.md`, or `author.md` in the folder of that figure |

The defaults are one author's taste, formed over many rejected figures.

## What it found out the hard way

- **Variety comes from independent artists**, not from asking one artist for variants.
- **Figure 1 needs good references; experiment figures are better without.** For plots, references narrow the artist's thinking.
- **A figure that shows only totals stays poor however well it is drawn.** Plan for individual cases, runs and distributions.
- **Do not turn a remark into a rule.** "Too much blank space" turned into a number gives a figure that is full and ugly.
- **More review is not better.** One proofreading for facts, after the pick. Looks are for your eye.

## Licence and credits

Apache License 2.0. The fonts in `fonts/` are under the SIL Open Font License 1.1. PyMuPDF, a dependency, is under the AGPL.

The reference figures come from papers led by Yue Huang, Yuchen Ma and their co-authors. Two are included under CC BY 4.0, two are fetched from arXiv during the installation; [their sources](kinds/first-figure/pool/README.md) are
listed beside them.
