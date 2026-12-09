# 项目自包含静态开源字体目录（XeLaTeX / VividBooK）

本目录收录全书编译所需的全部中文字体（**全部为静态 Regular / Bold / Medium 文件，SIL Open Font License 1.1 开源可自由分发**），在 `template/vividbook.cls` 的 `chinesefont=portable` 模式下通过 `Path = assets/fonts/` 直接加载，避免 XeTeX 不支持可变字体 `wght` 轴导致的字重退化，并确保项目迁移至任意 Windows / macOS / Linux 机器均可零系统字体依赖编译出一致效果：

| 文件 | 字族与字重 | 用途 | 许可 |
| :--- | :--- | :--- | :--- |
| `SourceHanSerifCN-Regular.otf` | 思源宋体 Regular | 正文宋体 | SIL OFL 1.1 |
| `SourceHanSerifCN-Bold.otf` | 思源宋体 Bold | 正文加粗 | SIL OFL 1.1 |
| `SourceHanSansCN-Regular.otf` | 思源黑体 Regular | 中文黑体 | SIL OFL 1.1 |
| `SourceHanSansCN-Bold.otf` | 思源黑体 Bold | 章/节/目录/盒子标题 | SIL OFL 1.1 |
| `LXGWWenKai-Regular.ttf` | 霞鹜文楷 Regular | 定理/定义/引理/命题楷体陈述 | SIL OFL 1.1 |
| `LXGWWenKai-Medium.ttf` | 霞鹜文楷 Medium | 楷体定理框内加粗术语 | SIL OFL 1.1 |

西文与数学字体由 LaTeX `newtx` / `TeXGyreTermesX` / `lmodern` 原生提供。
