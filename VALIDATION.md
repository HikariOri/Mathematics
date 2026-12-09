# 验证记录

## 初始构建验证（Linux / Python typst 0.15.2）

- 编译器：Python typst 0.15.2，Linux 环境，Noto CJK 字体。
- main.typ：通过，7 页。检查 PDF 文本及集合论页面视觉效果。
- diagrams-demo.typ：通过，3 页。真实下载并编译 CeTZ 0.3.4、Fletcher 0.5.8 及依赖，检查图形页面视觉效果。
- tests/smoke.typ：通过，覆盖 8 种编号环境、证明/解答、数学符号函数、章节编号及跨章节引用。PDF 文本显示定理 1.1、定理 2.1 和公式 (1.1)、(2.1)。
- Python 脚本 scripts/plot.py：通过，重新生成 SVG 后正文编译通过。
- Jupyter：nbformat 格式验证通过，全部代码单元在共享 Python 命名空间中顺序执行通过。nbclient 完整内核启动测试因运行环境禁止 TCP 网络接口操作而失败；未声称完整 Jupyter 交互测试通过。

## 符号库优化验证（Windows 11 / Typst CLI 0.15.1）

- 编译器：Windows 11 本机 Typst CLI `0.15.1`，通过 `scripts/build.ps1` 验证。
- `templates/symbols.typ`：移除与 Typst 原生重复的 `RR`/`NN`/`ZZ`/`QQ`/`CC`/`PP`/`EE`/`norm`/`absval`，保留 `prob`/`expect`/`setof`/`inner`（保留 Typst 0.15 兼容的 `chevron.l`/`chevron.r`，未采用已失效的 `angle.l`/`angle.r`），新增 `variance`/`covariance`，并将导数封装升级为支持任意阶数（兼容数学模式与代码模式 `n: 1`）的 `dv`/`pdv`。
- `scripts/build.ps1 -Target book`：通过，生成 `output/mathematics.pdf`（未安装 Noto/思源字体时正常回退至 SimSun / Microsoft YaHei）。
- `scripts/build.ps1 -Target test`：通过，生成 `output/smoke.pdf`，验证原生数集与 `norm`/`abs`、新版自定义符号函数、高阶导数及公式内引用。
- `chapters/new-chapter.typ.example`：通过临时入口编译验证，确认新章节骨架可直接复用。
## 六大学科完整笔记整合验证（Windows 11 / Typst CLI 0.15.1）

- 整合目录：`chapters/01-set-theory/`（集合论，150 题）、`chapters/02-linear-algebra/`（线性代数，136 题）、`chapters/03-calculus/`（微积分，140 题）、`chapters/04-probability-theory/`（概率论，120 题）、`chapters/05-mathematical-statistics/`（数理统计，120 题）、`chapters/06-stochastic-processes/`（随机过程与随机微积分，120 题），每章均拆分为 `notes.typ`、`exercises.typ`、`main.typ`。
- 模板增强：`templates/symbols.typ` 新增 `std`/`corr`/`iid`/`ind`/`tr`/`rank`/`span`/`diag`/`im`/`proj`/`adj`/`vecop`/`argmin`/`argmax`；`templates/theorems.typ` 改为可跨页断行并固定标题（`sticky: true`）；`templates/book.typ` 增加统一表格样式。
- `scripts/build.ps1 -Target book`：通过，生成 `output/mathematics.pdf`（共 339 页，约 10.38 MB），零编译错误、零重复标签、零未解析引用。
- `scripts/build.ps1 -Target test`：通过，生成 `output/smoke.pdf`，覆盖全部新增符号与数学环境。
- 静态扫描：全仓 `chapters/` 下 `\frac`、`\begin{`、`\mathbb`、`<svg`、`Slider`、`Current value unavailable`、`angle.l`/`angle.r` 残留为 `0`；习题总数验证为 `786` 道（150 + 136 + 140 + 120 + 120 + 120）。
## 学术专著排版升级、多部分目录与 Python 实验验证（Windows 11 / Typst CLI 0.15.1 / web3）

- **多部分架构与双层目录**：六大数学主题升级为独立数学部分（`第一部分` 至 `第六部分`），配备罗马页码前言+总目录（`总目录`）及每部分扉页自动生成的局部目录（`本部分目录`，带点击跳转与对齐页码）；章号全书连续递增，实现跨部分公式、三线表、插图与定理的无缝交叉引用，全书末尾统一输出 `references/library.bib`（24 部经典教材，IEEE 样式）。
- **LaTeX 专著视觉风格**：正文切换至本机已安装的 `New Computer Modern` + `Noto Serif SC`，数学公式使用 `New Computer Modern Math`，实现零字体警告编译；采用经典 `booktabs` 三线表、`amsthm` 风格定理/定义/例/注/证明/紧凑习题环境、`#key-eq` 关键公式框与 `fancyhdr` 运行页眉页脚；彻底清除所有 Emoji 星级与 AI 刷题计划文本。
- **Python 实验与矢量插图**：在新建的 Conda `web3` 环境（Python 3.12 + `numpy`/`scipy`/`matplotlib`/`sympy`/`pandas`/`scikit-learn`/`ipykernel`/`nbformat`/`nbclient`）中注册 Jupyter 内核 `web3`，通过 `scripts/build_notebooks_and_figures.py` 真实执行全部 6 份实验 Notebook（`notebooks/01_set_theory.ipynb` 至 `06_stochastic_processes.ipynb`），在 `assets/figures/` 生成并保存 26 张学术矢量 SVG 插图（正文实际嵌入 25 处）。
- **按章分文件重构（`parts/`）**：将原 `chapters/0X-*/notes.typ` 迁移并拆分为 `parts/01-set-theory/` 至 `parts/06-stochastic-processes/` 下的一章一文件结构（共 6 个数学部分、48 个实质大章 = 42 章正文 + 6 章综合习题与参考答案），移除旧版 `chapters/`、`notebooks/derivative.ipynb`、`scripts/plot.py`。
- **最终编译与目录验证**：
  - `scripts/build.ps1 -Target book`：退出码 0，**零错误、零警告**，生成 `output/mathematics.pdf`（321 页，11.36 MB）。
  - `scripts/build.ps1 -Target test`：退出码 0，**零错误、零警告**，生成 `output/smoke.pdf`。
  - 目录页数验证：总目录占 2 页（第 2–3 页，列 6 部分 + 48 章），全部 6 个部分的扉页与局部目录（`本部分目录`，列章 + 节）均严格单页完整呈现（分别位于第 4、53、106、159、212、269 页），全书末尾第 321 页统一输出参考文献。
- 未验证：VS Code/Tinymist GUI 操作；本次未重新联网编译 `diagrams-demo.typ`（源码未变动）。

## ElegantBook × VividBooK × latexzero 视觉重设计验证（Windows 11 / Typst CLI 0.15.1）

- **参考体系融合**：吸收 ElegantBook、ElegantNote、`shunnli/latexzero`（`tcolorbox` `attach boxed title to top left` 样式）与 `Azure1210/VividBooK`（含全出血 Part 扉页与多主题色系）的核心排版语言，全面重构 `templates/book.typ` 与 `templates/theorems.typ`。
- **关键排版升级**：
  - **六部分独立 VividBooK 主题色**：Part I 深翡翠青 `#0f766e`、Part II 皇家钴蓝 `#005f99`、Part III Legrand 琥珀橙 `#c05621`、Part IV 深靛蓝 `#3730a3`、Part V 森林绿 `#166534`、Part VI 酒红梅 `#881337`，贯穿 Part 扉页、局部目录、章首横幅、节号徽章、三线表顶底线、交叉引用与运行页眉页脚；参考文献页自动恢复主色调 `#005f99` 并采用英文 `lang: "en"` 避免多作者条目出现中文“和”。
  - **建筑感封面与全出血 Part 扉页**：封面采用左侧全高渐变色带、右上角协调几何环、六大专题双栏彩色卡片及垂直居中的底部元信息栏；各 Part 扉页配备 `75mm` 渐变顶栏、完整衬线罗马数字水印（`I`–`VI`）、英文副标题、导读摘要与单页装框的 `本部分目录`（等宽章号徽章 + 点线引导）。
  - **`tcolorbox` 悬浮标签定理框**：定义（翡翠绿）、定理（钴蓝）、引理/推论（青蓝）、命题（暖橙）均采用顶部边框悬浮彩色胶囊标题风格；例题（淡左线 + 句末 `$diamond.stroked$`）、注记（淡紫左饰框）、证明（楷体徽章 + `$square$`）、解（暖橙徽章）、习题（紧凑徽章）与 `#key-eq` 关键公式双侧强调卡层次清晰。
  - **插图与细节打磨**：在 `web3` 环境下重绘并重跑 `notebooks/02_linear_algebra.ipynb` 优化 `assets/figures/la_svd_geometry.svg`（`σ₂u₂` 标签加白底引导线彻底消除重叠）；修复总目录单/两位章号对齐、线性代数孤立小标题及习题行内列向量过挤问题。
- **最终编译与视觉验收**：
  - `scripts/build.ps1 -Target book`：退出码 0，**零错误、零警告**，生成 `output/mathematics.pdf`（**337 页，11.97 MB**）。
  - `scripts/build.ps1 -Target test`：退出码 0，**零错误、零警告**，生成 `output/smoke.pdf`。
  - 视觉抽检：将封面、总目录（单页）、Part I–III 扉页与局部目录、正文定理/表格/SVD 插图、习题页与末尾参考文献页渲染为 PNG 逐页复核，全部通过（零截断、零重叠、零孤行、零字体回退警告）。

## 经典中文 LaTeX 模板重构与第一部分（集合论）教材化样板验证（Windows 11 / Typst CLI 0.15.1）

- **全书脚本路径清除**：清除 `parts/` 下 28 个 `.typ` 文件中全部 `notebooks/0X_*.ipynb` 与脚本路径引用（插图题注、Part 导读与正文残留均为 `0`）。
- **经典中文 LaTeX 字体与 ElegantBook 书卷风模板重构（`templates/book.typ`、`templates/theorems.typ`）**：
  - 字体体系：正文采用 `New Computer Modern + Noto Serif SC`（宋体），标题与定理栏采用 `Segoe UI + Noto Sans SC`（西文无衬线与中文黑体同族且修复英文撇号全角字距），定理/定义/引理/命题正文采用 `New Computer Modern + KaiTi`（楷体，内嵌加粗术语自动切换黑体），导读采用仿宋，数学公式采用 `New Computer Modern Math`。
  - 视觉克制化：全书统一普鲁士学术蓝（`#004b7a`）单主色，去除 6 部分彩虹配色、封面卡片堆砌、Part 渐变大横幅、章首卡片框以及证明/例题/注记/习题的彩色胶囊标签；核心定理/定义/引理/命题保留语义多色简洁方框（翡翠深绿、普鲁士蓝、钢青、赭橙）与集成顶栏；全书正文统一 2em 首行缩进与纯白底 Booktabs 三线表。
- **第一部分（集合论）教材级重写（`parts/01-set-theory/`）**：
  - 彻底改写 6 章正文，消除 GPT 条目清单腔与速查表，补齐空集唯一性、幂集基数、无限德摩根律、示性函数容斥原理、库拉托夫斯基有序对、等价关系与划分基本定理、双射可逆性、像与原像保持性、集合上下极限对偶、狄金 $\pi$-$\lambda$ 定理、超滤子二分刻画、康托尔–施罗德–伯恩斯坦定理（无选择公理构造证明）、超限归纳法、无绝对全集定理、佐恩引理推哈梅尔基以及康托尔三分集与维塔利不可测集等完整证明。
  - 规范化 150 道综合习题与参考答案：移除 `[基础]`/`[进阶]` 等方括号标签与末尾解题模板表；修复 `|A inter B| / |A union B|` 等竖线分数解析错误与行内 $4 \times 4$ 矩阵、幂集长公式溢出；将参考答案改为基于 `@ex:sets:N` 的动态可跳转术语列表，彻底修复原 `+` 列表按小节重置为 `1.` 的排版错误。
- **最终编译与两轮高清视觉复核（140 DPI）**：
  - `scripts/build.ps1 -Target book`：退出码 0，**零错误、零警告**，生成 `output/mathematics.pdf`（**324 页，12.03 MB**）。
  - `scripts/build.ps1 -Target test`：退出码 0，**零错误、零警告**，生成 `output/smoke.pdf`。
  - 对封面、总目录（单页 `ii`）、第一部分扉页与局部目录（单页）、第 1/4/5 章正文与证明、第 7 章习题与参考答案共 10+ 个关键页面完成两轮 PNG 视觉验收，全部通过。

## VividBooK 精修、Book 字重数学公式与自包含字体迁移验证（Windows 11 / Typst CLI 0.15.1）

- **五项针对性精修**：
  1. **对称 2 页总目录**：放宽各部分间隔与章间行距，第 `ii` 页排布第一至第三部分（第 1–24 章），第 `iii` 页排布第四至第六部分（第 25–48 章）与参考文献，彻底消除拥挤与跨页孤章。
  2. **VividBooK / Legrand Orange 风格 Part 扉页与章首**：采用全出血哑光建筑横幅 + 实色 `PART I` / `CHAPTER N` 编号块 + 清爽正文导读 + 舒展局部目录；封面保持简洁无插画。
  3. **定理框强调等高化**：将楷体定理框内 `*加粗词*` 改为等高宋体半粗（`0.97em, weight: 600`）+ 主题深色点缀，彻底消除切至粗黑无衬线导致的“文字突然放大”。
  4. **LaTeX 级饱满数学公式**：`show math.equation` 显式启用 Typst 内置 `New Computer Modern Math` 的 `weight: 450`（Book 光学字重），`A \ B =` 等公式笔画显著饱满清晰。
  5. **跨平台零系统字体依赖**：在 `assets/fonts/` 中自包含全部 4 套 SIL OFL 1.1 开源字体（`NotoSerifSC-VF.ttf`、`NotoSansSC-VF.ttf`、`NotoSans-VF.ttf`、`LXGWWenKai-Regular.ttf` 霞鹜文楷），并在 `scripts/build.ps1`、`scripts/build.py` 与 `.vscode/settings.json`（`tinymist.fontPaths`）统一配置 `font-path`。
- **最终便携编译与视觉验收**：
  - `typst compile --root . --ignore-system-fonts --font-path assets/fonts main.typ output/mathematics.pdf`：退出码 0，**零错误、零警告**，生成 `output/mathematics.pdf`（**329 页，12.05 MB**）。
  - `typst compile --root . --ignore-system-fonts --font-path assets/fonts tests/smoke.typ output/smoke.pdf`：退出码 0，**零错误、零警告**。
  - `preview_v6`（160 DPI，在 `--ignore-system-fonts` 下渲染）5/5 页全部通过视觉复核。

## 迁移至原生 LaTeX + VividBooK（Windows 11 / MiKTeX 25.12 XeLaTeX + Biber）

- **工具链与模板迁移**：通过 `winget` 安装 **MiKTeX 25.12** 并开启宏包自动拉取；克隆并深度定制 [Azure1210/VividBooK](https://github.com/Azure1210/VividBooK) 的 `vividbook.cls`：
  - 新增 `chinesefont=portable` 选项，直接从 `assets/fonts/` 加载 6 个**静态 SIL OFL 1.1 开源中文字体**（`SourceHanSerifCN-Regular/Bold.otf`、`SourceHanSansCN-Regular/Bold.otf`、`LXGWWenKai-Regular/Medium.ttf`），彻底解决 XeTeX 不支持可变字体 `wght` 轴的字重退化问题并确保跨平台迁移零系统字体依赖。
  - 去除封面/章首/Part 背景图强依赖，提供简洁书卷风无图封面、清爽章首横幅与 `pgfornament` + `titletoc` 局部目录 Part 扉页（并在 `\backmatter` 前调用 `\stopcontents[parts]` 防止参考文献渗入局部目录）。
  - 统一 `hyperref` 链接色为普鲁士学术蓝 `structurecolor`（局部目录内深墨色），替换旧版 `fontawesome` 为跨平台 `fontawesome5`，修复上游 `example` 参数、`proof` 句末 $\square$ 与目录宽度细节。
- **矢量插图与第一部分（集合论）完整迁移**：
  - 通过 `web3` 环境重跑全部 6 份 Jupyter 实验，将 24 张插图同步导出为 LaTeX 原生矢量 PDF（`assets/figures/*.pdf`），并将第 3 章映射图升级为原生 TikZ 矢量绘制。
  - 完成 `main.tex`、`styles/mathmacros.tex` 及第一部分全部 7 个 `.tex` 文件（6 章教材级正文 + 150 道习题与可点击跳转参考答案），旧 Typst 源文件已安全清理并备份至临时区待第二至第六部分迁移复用。
- **编译与视觉验收**：
  - `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/build.ps1 -Target book`（`xelatex -> biber -> xelatex -> xelatex`）：退出码 `0`，零错误、零未解析引用、零未解析文献，生成 `output/mathematics.pdf`（**55 页**）。
  - 使用 `pypdfium2` 渲染 10 页 2× 高清 PNG（封面、总目录、第一部分扉页与局部目录、第 1/3/4 章正文、韦恩图/TikZ 矢量图、第 7 章习题与参考答案、Biber 参考文献），完成两轮像素级视觉验收，**10/10 全部通过**。

## 目录层级、Part 扉页与章首布局精修验证（MiKTeX 25.12 XeLaTeX + Biber）

- **1:1 复刻原版 VividBook 视觉体系（仅去除背景图，`main.tex`、`vividbook.cls`）**：
  - **配色与图标**：启用原版 VividBook 默认天蓝主色调（`green` 选项，`structurecolor = RGB(0, 174, 247)`、`ocre = RGB(146, 218, 243)`、`coverlinecolor = RGB(245, 250, 246)`），恢复全部原生 `fontawesome5` 图标（章首 `\faModx`、节号与页脚 `\faGg`、页眉 `\faPaperPlane[regular]`、页脚 `\faLink`/`\faUnlink`）及页眉橙色分隔线。
  - **无图原版封面**：严格沿用 VividBook `\maketitle` 排版结构（柔和色带、`\Huge` 主标题、`\Large` 副标题、灰色元信息表、底部居中斜体说明），仅省略顶部插图与右下角贴纸。
  - **原版紧凑多级目录**：严格照搬 VividBook `titlecontents` 尺寸（正文等高字号，章 `14mm` 无引导点、节 `14mm`/`7mm`、小节 `25mm`/`10.5mm`，Part 局部目录 `lchapter`/`lsection` 同步采用 `14mm`/`7mm`），彻底消除编号与标题间缝隙过大问题；Part 导航栏沿用 `[ 1 ]` + 居中 `[ 第 1 部分 * 集合论 ]`。
  - **原版 Part 扉页与圆角章首**：Part 扉页采用天蓝 `第一部分` + `pgfornament`（72/73/85）+ 居中悬浮 `第 1 部分目录` 胶囊与 `tcolorbox`；章首与目录/参考文献标题采用原版 `ocre` 2pt 圆角横幅（`rounded corners=15pt`）+ `\faModx`。
- **主流数学专著字重与全书框体统一（`vividbook.cls`、`styles/mathmacros.tex`、`parts/01-set-theory/0[1-6]-*.tex`）**：
  - 将 `chinesefont=portable` 主粗体映射为思源黑体（与原版 VividBook / `ctex` 规则一致），章首保持 `LXGWWenKai-Medium` 楷体，所有 Box 内部正文统一为与外部正文一致的思源宋体（Box 标题栏保持黑体），并清除第 1–6 章正文与定理/定义框内 129 处行内加粗（仅保留 7 处三线表表头加粗）。
  - 彻底统一全书所有 Box 视觉语言：`definition` / `theorem` / `proposition` / `lemma` / `corollary` / `axiom` / `postulate` / `example`（取代原先割裂的灰底阴影 `wwexample`）及 `keyeq` 均采用统一的 `arc=3pt`、`0.6pt` 边线、`4%` 浅底与无外括号的悬浮黑体标题标签，并采用高对比和谐色系。
  - 修复 `proof` / `solution` / `remark` 因多余换行与 `\;` 导致的过大空白（统一收紧为 `\hspace{0.45em}\ignorespaces`）。
  - 修复 `\setmonofont{lmmono10-regular.otf}[AutoFakeBold=1.5]` 及 `\SetSymbolFont{stmry}{bold}{U}{stmry}{m}{n}`，彻底消除全部 `LaTeX Font Warning`。
- **编译与视觉验收**：`scripts/build.ps1 -Target book` 退出码 `0`（57 页，**零错误、零 `LaTeX Font Warning`、封面/目录/章首零 `Overfull \hbox`、零未解析引用**），对封面、总目录、Part 扉页、章首及第 6/8/10 页各类 Box 与证明排版完成 2× PNG 逐页核验通过。

## 全书六大数学部分完整迁移、重写与最终验收（MiKTeX 25.12 XeLaTeX + Biber + web3）

- **全书规模与架构**：全部六大数学部分完成教材级 LaTeX（`VividBooK` 无图 1:1 风格）迁移与重写，共 **48 章**（42 章正文 + 6 章综合习题与可点击参考答案），累计 **786 道习题与 786 条 `\solitem` 可点击解答**：
  - 第一部分 `parts/01-set-theory/`（集合论）：第 1–7 章，150 题，3 张矢量 PDF + 原生 TikZ 映射图。
  - 第二部分 `parts/02-linear-algebra/`（线性代数）：第 8–16 章，136 题，4 张矢量 PDF。
  - 第三部分 `parts/03-calculus/`（微积分与数学分析基础）：第 17–24 章，140 题，5 张矢量 PDF。
  - 第四部分 `parts/04-probability-theory/`（概率论）：第 25–32 章，120 题，4 张矢量 PDF。
  - 第五部分 `parts/05-mathematical-statistics/`（数理统计）：第 33–40 章，120 题，4 张矢量 PDF。
  - 第六部分 `parts/06-stochastic-processes/`（随机过程与随机微积分）：第 41–48 章，120 题，4 张矢量 PDF。
- **全书编译与静态审计**：
  - `scripts/build_notebooks_and_figures.py`（`web3` 内核）：全部 6 份 Notebook 顺序执行通过，同步更新 24 张矢量 PDF/SVG 插图（修复 `stat_ci_coverage.pdf` 标题 `95%` 字符与图例留白）。
  - `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/build.ps1 -Target book`：退出码 `0`，生成 `output/mathematics.pdf`（**401 页**），**零错误、零 `LaTeX Font Warning`、零未解析交叉引用、零未解析文献引用、零重复标签**；全仓 `parts/` 下脚本/Notebook 路径残留为 `0`，非表头行内加粗残留为 `0`。
- **两轮全书视觉 QA 验收（覆盖封面、总目录、全部 6 个 Part 扉页、各部分正文/图表与末尾参考文献）**：
  - 修复第二、第六部分局部目录跨页溢出及陈旧页眉问题，全部 6 个 Part 扉页严格单页呈现；修复 9 处超宽表格/公式溢出、9 处 `第 第一部分 部分` 重复部分引用、三位数目录页码留白、证明末 $\square$ 左对齐孤行及 `图 34.1` 标题字符与图例遮挡。
  - 按阅读偏好将全书全部 99 个表格与 25 幅插图统一改为 `[H]` 原地排布（配合 `float` 宏包与 `\raggedbottom`），杜绝大表浮动打断正文段落；最终产物 `output/mathematics.pdf`（**408 页**）零错误、零字体警告、零未解析引用。
  - 新增 Windows GitHub Actions 自动编译与 Release 发布流水线 `.github/workflows/release-pdf.yml`（`windows-latest` + MiKTeX 缓存 + `scripts/build.ps1` + `softprops/action-gh-release@v2`）。
