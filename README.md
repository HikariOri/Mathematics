# Mathematics Monograph — VividBooK LaTeX 工程

基于 [Azure1210/VividBooK](https://github.com/Azure1210/VividBooK) 定制的中文数学专著 LaTeX 工程（XeLaTeX + Biber + Computer Modern 数学字体 + `mleftright` + `tcolorbox` + `titletoc`），共 20 篇、140 章、2,496 道习题与参考答案，配套 `web3` Conda 环境的 20 份 Jupyter 数值/符号实验与 52 张原生矢量 PDF 插图。

## 1. 快速开始（Windows 11 / macOS / Linux）

1. 安装 **MiKTeX**（Windows：`winget install --id MiKTeX.MiKTeX -e` 并开启按需自动安装宏包）或 **TeX Live**。
2. **零系统字体依赖**：项目已在 `assets/fonts/` 中自包含全部 6 个静态 **SIL OFL 1.1** 开源中文字体（思源宋体 Regular/Bold、思源黑体 Regular/Bold、霞鹜文楷 Regular/Medium），`template/vividbook.cls` 通过 `chinesefont=portable` 直接从 `assets/fonts/` 加载，迁移到任意系统无需另装中文字体。
3. 在项目根目录执行一键编译：

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts/build.ps1 -Target book
```

或跨平台 Python 构建：

```bash
python scripts/build.py book
```

编译产物输出至 `output/mathematics.pdf`（中间文件隔离在 `build/`，执行 `scripts/build.ps1 -Target clean` 可清理）。在 VS Code 中安装 **LaTeX Workshop** 扩展后亦可直接保存编译与预览。

## 2. 工程目录结构

```text
Mathematics/
  main.tex                          全书唯一 LaTeX 入口（XeLaTeX + Biber）
  template/
    vividbook.cls                   定制 VividBooK 文档类与专著版式/框体/习题环境
  macros/
    math.tex                        全书统一纯数学符号、算子与微分宏
  parts/
    01-set-theory/                      第一部分：集合论（6 章正文 + 150 道习题与答案）
    02-linear-algebra/                  第二部分：线性代数（8 章正文 + 136 道习题与答案）
    03-calculus/                        第三部分：微积分与数学分析基础（7 章正文 + 140 道习题与答案）
    04-probability-theory/              第四部分：概率论（7 章正文 + 120 道习题与答案）
    05-mathematical-statistics/         第五部分：数理统计（7 章正文 + 120 道习题与答案）
    06-stochastic-processes/            第六部分：随机过程与随机微积分（7 章正文 + 120 道习题与答案）
    07-abstract-algebra/                第七部分：抽象代数（5 章正文 + 60 道习题与答案）
    08-number-theory/                   第八部分：数论（6 章正文 + 72 道习题与答案）
    09-cryptography/                    第九部分：密码学（6 章正文 + 120 道习题与答案）
    10-matrix-analysis/                 第十部分：矩阵分析（6 章正文 + 160 道习题与答案）
    11-vector-analysis/                 第十一部分：矢量分析（5 章正文 + 120 道习题与答案）
    12-complex-analysis-and-transforms/ 第十二部分：复变函数与积分变换（5 章正文 + 240 道习题与答案）
    13-measure-theory/                  第十三部分：测度论（5 章正文 + 120 道习题与答案）
    14-ode-and-pde/                     第十四部分：常微分方程与偏微分方程（6 章正文 + 180 道习题与答案）
    15-numerical-analysis/              第十五部分：数值分析（6 章正文 + 200 道习题与答案）
    16-optimization-theory/             第十六部分：优化理论（5 章正文 + 120 道习题与答案）
    17-information-theory/              第十七部分：信息论（6 章正文 + 128 道习题与答案）
    18-time-series/                     第十八部分：时间序列分析（5 章正文 + 60 道习题与答案）
    19-game-theory/                     第十九部分：博弈论（6 章正文 + 60 道习题与答案）
    20-financial-mathematics/           第二十部分：金融数学（6 章正文 + 70 道习题与答案）
  assets/
    fonts/                              自包含静态 SIL OFL 1.1 中文字体（思源宋/黑 + 霞鹜文楷）
    figures/                            52 张原生矢量 PDF 学术插图
  notebooks/                            20 份对应各数学部分的 Jupyter 实验（Python web3 内核）
  references/library.bib                全书统一 BibLaTeX 学术参考文献（52 部经典教材）
  scripts/
    build.ps1 / build.py                XeLaTeX -> Biber -> XeLaTeX×2 自动化构建脚本
    build_notebooks_and_figures.py      批量执行第 1–6 篇实验并导出前 24 张矢量 PDF 插图
    build_extended_notebooks_and_figures.py 批量执行第 7–20 篇实验并导出后 28 张矢量 PDF 插图
  .vscode/                              LaTeX Workshop 配置与构建任务
```

## 3. VividBooK 核心特性与定制说明

- **简洁无图封面与多层级目录**：保留原版 VividBooK 1:1 视觉语言（去背景图版）；全书具备三级总目录（`\tableofcontents`，列出 Part → Chapter → Section）与全部 20 个 Part 扉页严格单页呈现的 `titletoc` 局部目录（`第 N 部分目录`，列出 Chapter 与 Section），并针对三位数章号与四位数页码拓宽了目录缩进，通过 `\stopcontents[parts]` 防止末尾参考文献混入局部目录。
- **纯正 LaTeX 数学排版**：默认采用经典 Computer Modern 数学字体（`math=cm`）并全局启用 `\usepackage{mleftright}\mleftright` 消除 `\left...\right` 与函数名/标点之间的多余间距，结合 `amsmath`/`mathtools`/`stmaryrd`/`esint`，提供完全统一的 VividBooK 圆角悬浮黑体标题 `tcolorbox` 体系（`definition`、`theorem`、`proposition`、`lemma`、`corollary`、`axiom`、`example`、`keyeq`，框内统一为外部正文宋体、去标题外括号），以及紧凑对齐的 `proof`（行末右对齐 $\square$）、`remark`、`mathexercise` 与可点击跳转 `\solitem` 参考答案（全书共 20 篇、140 章、2,496 道习题与答案）。
- **Jupyter 数学实验（`web3` 环境）**：20 份 Notebook（`notebooks/01_set_theory.ipynb` 至 `20_financial_mathematics.ipynb`）绑定 `Python (web3)` 内核，运行 `C:\Users\yaoji\miniconda3\envs\web3\python.exe scripts/build_notebooks_and_figures.py` 与 `scripts/build_extended_notebooks_and_figures.py` 可一键重跑全部实验并同步更新 `assets/figures/*.pdf` 矢量插图。
