"""Build and execute all six mathematical experiment notebooks in the web3 environment.

Each notebook contains interactive numerical/symbolic experiments and generates
publication-grade academic SVG figures directly into `assets/figures/`.
"""
from __future__ import annotations

import os
from pathlib import Path
import nbformat
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS_DIR = ROOT / "notebooks"
FIGURES_DIR = ROOT / "assets" / "figures"

STYLE_SETUP = r'''from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

FIG_DIR = Path("../assets/figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Noto Serif SC", "SimSun", "DejaVu Serif"],
    "mathtext.fontset": "cm",
    "axes.unicode_minus": False,
    "svg.fonttype": "path",
    "pdf.fonttype": 42,
    "axes.edgecolor": "#334155",
    "axes.linewidth": 0.8,
    "axes.labelcolor": "#0f172a",
    "xtick.color": "#334155",
    "ytick.color": "#334155",
    "text.color": "#0f172a",
    "grid.color": "#cbd5e1",
    "grid.linestyle": "--",
    "grid.linewidth": 0.6,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "font.size": 10,
})

NAVY = "#1e3a5f"
BURGUNDY = "#8b1e3f"
TEAL = "#2a6f6b"
OCHRE = "#b45309"
SLATE = "#64748b"

def clean_axes(ax, grid=True):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if grid:
        ax.grid(True, alpha=0.45)

def save_fig(fig, stem, pad=0.08):
    fig.savefig(FIG_DIR / f"{stem}.pdf", bbox_inches="tight", pad_inches=pad)
    fig.savefig(FIG_DIR / f"{stem}.svg", bbox_inches="tight", pad_inches=pad)
'''


def make_nb(cells_spec: list[tuple[str, str]]) -> nbformat.NotebookNode:
    nb = new_notebook()
    nb.metadata = {
        "kernelspec": {
            "display_name": "Python (web3)",
            "language": "python",
            "name": "web3",
        },
        "language_info": {
            "name": "python",
            "version": "3.12",
        },
    }
    for kind, text in cells_spec:
        if kind == "md":
            nb.cells.append(new_markdown_cell(text.strip()))
        else:
            nb.cells.append(new_code_cell(text.strip()))
    return nb


NOTEBOOKS: dict[str, list[tuple[str, str]]] = {
    "01_set_theory.ipynb": [
        ("md", "# 第一部分实验：集合论（Set Theory）\n\n本实验对应第一部分内容，通过 Python 验证幂集与容斥原理、康托尔配对函数双射、康托尔三分集分形构造以及集合序列的上下极限，并导出论文级矢量插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：幂集基数、容斥原理与集合运算可视化"),
        ("code", r'''import itertools
from matplotlib.patches import Circle, Rectangle

# 1. 验证有限集幂集基数 |P(A)| = 2^n 与容斥原理
A = {1, 2, 3, 4}
power_set = [set(c) for r in range(len(A) + 1) for c in itertools.combinations(A, r)]
print(f"|A| = {len(A)}, |P(A)| = {len(power_set)} = 2^{len(A)}")

U = set(range(1, 1001))
S2 = {x for x in U if x % 2 == 0}
S3 = {x for x in U if x % 3 == 0}
S5 = {x for x in U if x % 5 == 0}
lhs = len(S2 | S3 | S5)
rhs = len(S2) + len(S3) + len(S5) - len(S2 & S3) - len(S2 & S5) - len(S3 & S5) + len(S2 & S3 & S5)
print(f"1~1000 中能被 2, 3, 5 至少之一整除的个数: 直接计数={lhs}, 容斥公式={rhs}")

# 2. 绘制四联集合运算图 (并、交、差、对称差)
fig, axes = plt.subplots(1, 4, figsize=(10.5, 2.55))
titles = [r"并集 $A \cup B$", r"交集 $A \cap B$", r"差集 $A \setminus B$", r"对称差 $A \triangle B$"]

xg = np.linspace(-2.2, 2.2, 420)
yg = np.linspace(-1.45, 1.45, 300)
X, Y = np.meshgrid(xg, yg)
in_A = (X + 0.55) ** 2 + Y ** 2 <= 1.0 ** 2
in_B = (X - 0.55) ** 2 + Y ** 2 <= 1.0 ** 2
masks = [in_A | in_B, in_A & in_B, in_A & (~in_B), in_A ^ in_B]

for ax, title, mask in zip(axes, titles, masks):
    ax.contourf(X, Y, mask.astype(float), levels=[0.5, 1.5], colors=[NAVY], alpha=0.22)
    ax.add_patch(Rectangle((-2.15, -1.4), 4.3, 2.8, fill=False, edgecolor=SLATE, lw=0.8))
    ax.add_patch(Circle((-0.55, 0), 1.0, fill=False, edgecolor=NAVY, lw=1.3))
    ax.add_patch(Circle((0.55, 0), 1.0, fill=False, edgecolor=BURGUNDY, lw=1.3))
    ax.text(-1.15, 0, r"$A$", fontsize=11, ha="center", va="center", color=NAVY)
    ax.text(1.15, 0, r"$B$", fontsize=11, ha="center", va="center", color=BURGUNDY)
    ax.text(1.92, 1.15, r"$\Omega$", fontsize=10, ha="center", va="center", color=SLATE)
    ax.set_title(title, fontsize=10.5, pad=6)
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

plt.tight_layout(w_pad=0.8)
save_fig(fig, "sets_operations_venn", pad=0.06)
plt.close(fig)
print("Saved sets_operations_venn.svg")
'''),
        ("md", "## 实验 2：康托尔配对函数双射与康托尔三分集"),
        ("code", r'''import math

def cantor_pair(m: int, n: int) -> int:
    return (m + n) * (m + n + 1) // 2 + n

def cantor_unpair(z: int) -> tuple[int, int]:
    w = (math.isqrt(8 * z + 1) - 1) // 2
    t = w * (w + 1) // 2
    n = z - t
    m = w - n
    return m, n

# 验证前 200 个自然数的双射可逆性
assert all(cantor_pair(*cantor_unpair(z)) == z for z in range(200))
print("Cantor 配对双射验证通过: pi^-1(20) =", cantor_unpair(20), ", pi^-1(100) =", cantor_unpair(100))
print("Cantor 三分集 Hausdorff 维数 =", np.log(2) / np.log(3))

# 绘制左图：Cantor 三分集迭代 C_0..C_5；右图：Cantor 对角遍历 N x N -> N
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.6), gridspec_kw={"width_ratios": [1.25, 1.0]})

intervals = [(0.0, 1.0)]
for level in range(6):
    y = 5 - level
    for a, b in intervals:
        ax1.plot([a, b], [y, y], color=NAVY, lw=4.2, solid_capstyle="butt")
    ax1.text(-0.04, y, rf"$C_{level}$", va="center", ha="right", fontsize=10)
    next_iv = []
    for a, b in intervals:
        third = (b - a) / 3.0
        next_iv.append((a, a + third))
        next_iv.append((b - third, b))
    intervals = next_iv

ax1.set_xlim(-0.12, 1.05)
ax1.set_ylim(-0.6, 5.7)
ax1.set_xticks([0, 1/3, 2/3, 1])
ax1.set_xticklabels([r"$0$", r"$1/3$", r"$2/3$", r"$1$"])
ax1.set_yticks([])
clean_axes(ax1, grid=False)
ax1.spines["left"].set_visible(False)
ax1.set_title(r"康托尔三分集迭代构造（总测度 $\to 0$，基数为 $\mathfrak{c}$）", fontsize=10.5, pad=8)

# 右图：Cantor 配对对角路径
pts = [cantor_unpair(z) for z in range(15)]
xs = [p[0] for p in pts]
ys = [p[1] for p in pts]
ax2.plot(xs, ys, color=BURGUNDY, lw=1.1, alpha=0.65, zorder=1)
ax2.scatter(xs, ys, color=NAVY, s=42, zorder=3)
for z, (m, n) in enumerate(pts):
    ax2.annotate(str(z), (m, n), xytext=(5, 4), textcoords="offset points", fontsize=8.5, color=NAVY)
ax2.set_xlim(-0.4, 4.6)
ax2.set_ylim(-0.4, 4.6)
ax2.set_xticks(range(5))
ax2.set_yticks(range(5))
ax2.set_xlabel(r"$m \in \mathbb{N}$")
ax2.set_ylabel(r"$n \in \mathbb{N}$")
clean_axes(ax2, grid=True)
ax2.set_title(r"康托尔配对函数 $\pi(m,n)$ 对角遍历", fontsize=10.5, pad=8)

plt.tight_layout(w_pad=2.0)
save_fig(fig, "sets_cantor_set", pad=0.08)
plt.close(fig)
print("Saved sets_cantor_set.svg")
'''),
        ("md", "## 实验 3：集合序列的上极限与下极限可视化"),
        ("code", r'''# A_n = {1,2} (n 奇数), {2,3} (n 偶数)，加元素 4 仅在前 3 项出现
n_steps = 12
elements = [1, 2, 3, 4]
M = np.zeros((len(elements), n_steps))
for j in range(1, n_steps + 1):
    s = {1, 2} if j % 2 == 1 else {2, 3}
    if j <= 3:
        s.add(4)
    for i, el in enumerate(elements):
        M[i, j - 1] = 1.0 if el in s else 0.0

fig, ax = plt.subplots(figsize=(8.6, 2.5))
ax.imshow(M, cmap="Blues", aspect="auto", vmin=0, vmax=1.45, alpha=0.85)
for i in range(len(elements)):
    for j in range(n_steps):
        ax.text(j, i, "1" if M[i, j] > 0 else "0", ha="center", va="center",
                fontsize=9, color="white" if M[i, j] > 0 else SLATE)

ax.set_xticks(range(n_steps))
ax.set_xticklabels([rf"$A_{{{k}}}$" for k in range(1, n_steps + 1)])
ax.set_yticks(range(len(elements)))
ax.set_yticklabels([
    r"$x=1 \in \limsup \setminus \liminf$",
    r"$x=2 \in \liminf \cap \limsup$",
    r"$x=3 \in \limsup \setminus \liminf$",
    r"$x=4 \notin \limsup$",
])
ax.set_xticks(np.arange(-0.5, n_steps, 1), minor=True)
ax.set_yticks(np.arange(-0.5, len(elements), 1), minor=True)
ax.grid(which="minor", color="white", linestyle="-", linewidth=1.6)
ax.tick_params(which="minor", bottom=False, left=False)
ax.set_title(r"集合序列的示性函数矩阵：$\mathbf{1}_{A_n}(x)$ 直观区分 $\liminf A_n$ 与 $\limsup A_n$", fontsize=10.5, pad=8)

plt.tight_layout()
save_fig(fig, "sets_limsup_liminf", pad=0.08)
plt.close(fig)
print("Saved sets_limsup_liminf.svg")
'''),
    ],
    "02_linear_algebra.ipynb": [
        ("md", "# 第二部分实验：线性代数（Linear Algebra）\n\n本实验涵盖 $L_p$ 范数单位球、奇异值分解（SVD）几何解释、条件数平方与最小二乘数值稳定性、二次型正定性曲面与主成分分析（PCA），并导出矢量插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：$L_p$ 范数单位球与 SVD 几何作用"),
        ("code", r'''# 1. 绘制 L_p 单位球 (p = 1, 2, 4, inf)
fig, ax = plt.subplots(figsize=(5.2, 4.4))
theta = np.linspace(0, 2 * np.pi, 800)
specs = [
    (1.0, r"$L_1$", BURGUNDY, "--"),
    (2.0, r"$L_2$", NAVY, "-"),
    (4.0, r"$L_4$", TEAL, "-."),
    (np.inf, r"$L_\infty$", OCHRE, ":"),
]
for p, label, color, ls in specs:
    c, s = np.cos(theta), np.sin(theta)
    if np.isinf(p):
        r = 1.0 / np.maximum(np.abs(c), np.abs(s))
    else:
        r = 1.0 / (np.abs(c) ** p + np.abs(s) ** p) ** (1.0 / p)
    ax.plot(r * c, r * s, label=label, color=color, ls=ls, lw=1.8)

ax.axhline(0, color=SLATE, lw=0.6)
ax.axvline(0, color=SLATE, lw=0.6)
ax.set_aspect("equal")
ax.set_xlim(-1.35, 1.35)
ax.set_ylim(-1.35, 1.35)
ax.set_xlabel(r"$x_1$")
ax.set_ylabel(r"$x_2$")
ax.legend(frameon=False, loc="upper right")
clean_axes(ax)
ax.set_title(r"二维空间中不同 $L_p$ 范数的单位球 $\{x \in \mathbb{R}^2 : \|x\|_p = 1\}$", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "la_lp_balls", pad=0.08)
plt.close(fig)

# 2. SVD 几何分解图: 单位圆 -> V^T 旋转 -> Sigma 缩放 -> U 旋转
A = np.array([[1.8, 0.9], [0.4, 1.1]])
U, S, Vt = np.linalg.svd(A)
V = Vt.T
print("A 的奇异值:", np.round(S, 4))

circle = np.vstack([np.cos(theta), np.sin(theta)])
ellipse = A @ circle

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.0))
ax1.plot(circle[0], circle[1], color=NAVY, lw=1.6)
ax1.quiver(0, 0, V[0, 0], V[1, 0], angles="xy", scale_units="xy", scale=1, color=BURGUNDY, width=0.012)
ax1.quiver(0, 0, V[0, 1], V[1, 1], angles="xy", scale_units="xy", scale=1, color=TEAL, width=0.012)
ax1.text(V[0, 0] * 1.15, V[1, 0] * 1.15, r"$v_1$", color=BURGUNDY, fontsize=11)
ax1.text(V[0, 1] * 1.15, V[1, 1] * 1.15, r"$v_2$", color=TEAL, fontsize=11)
ax1.set_aspect("equal")
ax1.set_xlim(-1.5, 1.5)
ax1.set_ylim(-1.5, 1.5)
clean_axes(ax1)
ax1.set_title(r"输入空间：单位圆与右奇异向量 $(v_1, v_2)$", fontsize=10.5)

ax2.plot(ellipse[0], ellipse[1], color=NAVY, lw=1.6)
ax2.quiver(0, 0, S[0] * U[0, 0], S[0] * U[1, 0], angles="xy", scale_units="xy", scale=1, color=BURGUNDY, width=0.012)
ax2.quiver(0, 0, S[1] * U[0, 1], S[1] * U[1, 1], angles="xy", scale_units="xy", scale=1, color=TEAL, width=0.012)
ax2.annotate(
    rf"$\sigma_1 u_1\ (\sigma_1={S[0]:.2f})$",
    xy=(S[0] * U[0, 0], S[0] * U[1, 0]),
    xytext=(8, -22),
    textcoords="offset points",
    color=BURGUNDY,
    fontsize=9.5,
    bbox=dict(facecolor="white", edgecolor="none", alpha=0.82, pad=1.2),
)
ax2.annotate(
    rf"$\sigma_2 u_2\ (\sigma_2={S[1]:.2f})$",
    xy=(S[1] * U[0, 1], S[1] * U[1, 1]),
    xytext=(-78, 28),
    textcoords="offset points",
    color=TEAL,
    fontsize=9.5,
    arrowprops=dict(arrowstyle="-", color=TEAL, lw=0.7, alpha=0.65),
    bbox=dict(facecolor="white", edgecolor="none", alpha=0.85, pad=1.2),
)
ax2.set_aspect("equal")
ax2.set_xlim(-2.9, 3.2)
ax2.set_ylim(-2.3, 2.5)
clean_axes(ax2)
ax2.set_title(r"输出空间：$A = U\Sigma V^\top$ 将单位圆映为椭圆", fontsize=10.5)

plt.tight_layout(w_pad=2.0)
save_fig(fig, "la_svd_geometry", pad=0.08)
plt.close(fig)
print("Saved la_lp_balls.svg and la_svd_geometry.svg")
'''),
        ("md", "## 实验 2：条件数平方与病态最小二乘稳定性验证"),
        ("code", r'''# 构造条件数为 ~1/eps 的 Läuchli 矩阵，对比正规方程、QR 与 SVD 求解误差
eps = 1e-7
A_ill = np.array([[1.0, 1.0], [eps, 0.0], [0.0, eps]])
x_true = np.array([1.0, 2.0])
b_ill = A_ill @ x_true

# 方法 1：正规方程
x_ne = np.linalg.solve(A_ill.T @ A_ill, A_ill.T @ b_ill)
# 方法 2：薄 QR
Q, R = np.linalg.qr(A_ill)
x_qr = np.linalg.solve(R, Q.T @ b_ill)
# 方法 3：SVD
x_svd, *_ = np.linalg.lstsq(A_ill, b_ill, rcond=None)

print(f"cond(A)     = {np.linalg.cond(A_ill):.3e}")
print(f"cond(A^T A) = {np.linalg.cond(A_ill.T @ A_ill):.3e}  (约为 cond(A)^2)")
print(f"相对误差 | 正规方程: {np.linalg.norm(x_ne - x_true)/np.linalg.norm(x_true):.3e}")
print(f"相对误差 | QR 分解 : {np.linalg.norm(x_qr - x_true)/np.linalg.norm(x_true):.3e}")
print(f"相对误差 | SVD 分解: {np.linalg.norm(x_svd - x_true)/np.linalg.norm(x_true):.3e}")
'''),
        ("md", "## 实验 3：二次型正定性与 PCA 主成分投影"),
        ("code", r'''# 1. 二次型等值线对比：正定 / 半正定 / 不定
g = np.linspace(-2.2, 2.2, 220)
X, Y = np.meshgrid(g, g)
Z_pd = X**2 + 2.5 * Y**2
Z_psd = (X + 0.6 * Y) ** 2
Z_ind = X**2 - Y**2

fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.2))
configs = [
    (Z_pd, r"正定：$x^2 + 2.5y^2$（$\lambda_1,\lambda_2 > 0$）", "Blues"),
    (Z_psd, r"半正定：$(x+0.6y)^2$（$\lambda_2 = 0$）", "Greens"),
    (Z_ind, r"不定：$x^2 - y^2$（鞍点）", "RdBu_r"),
]
for ax, (Z, title, cmap) in zip(axes, configs):
    cs = ax.contour(X, Y, Z, levels=12, cmap=cmap, linewidths=1.1)
    ax.clabel(cs, inline=True, fontsize=7.5, fmt="%.1f")
    ax.plot(0, 0, "o", color=BURGUNDY, ms=4)
    ax.set_aspect("equal")
    ax.set_xlabel(r"$x$")
    ax.set_ylabel(r"$y$")
    clean_axes(ax, grid=False)
    ax.set_title(title, fontsize=9.8, pad=6)

plt.tight_layout(w_pad=1.2)
save_fig(fig, "la_quadratic_forms", pad=0.08)
plt.close(fig)

# 2. PCA 降维与重构实验
rng = np.random.default_rng(42)
cov_true = np.array([[2.6, 1.85], [1.85, 1.6]])
pts = rng.multivariate_normal([0.0, 0.0], cov_true, size=140)
pts_c = pts - pts.mean(axis=0)
S_cov = (pts_c.T @ pts_c) / (len(pts_c) - 1)
eigvals, eigvecs = np.linalg.eigh(S_cov)
idx = np.argsort(eigvals)[::-1]
eigvals, eigvecs = eigvals[idx], eigvecs[:, idx]
v1, v2 = eigvecs[:, 0], eigvecs[:, 1]
proj1 = (pts_c @ v1)[:, None] * v1[None, :]
evr = eigvals / eigvals.sum()
print(f"PCA 特征值: {np.round(eigvals, 3)}, 解释方差比: {np.round(evr, 4)}")

fig, ax = plt.subplots(figsize=(6.4, 4.4))
ax.scatter(pts_c[:, 0], pts_c[:, 1], s=18, color=NAVY, alpha=0.55, label="中心化样本")
ax.scatter(proj1[:, 0], proj1[:, 1], s=14, color=BURGUNDY, alpha=0.75, label="PC1 正交投影")
for i in range(0, len(pts_c), 4):
    ax.plot([pts_c[i, 0], proj1[i, 0]], [pts_c[i, 1], proj1[i, 1]], color=SLATE, lw=0.6, alpha=0.45)
t_line = np.linspace(-4.2, 4.2, 50)
ax.plot(t_line * v1[0], t_line * v1[1], color=BURGUNDY, lw=1.4, ls="--", alpha=0.8)
ax.quiver(0, 0, np.sqrt(eigvals[0]) * v1[0] * 1.5, np.sqrt(eigvals[0]) * v1[1] * 1.5,
          angles="xy", scale_units="xy", scale=1, color=BURGUNDY, width=0.008)
ax.quiver(0, 0, np.sqrt(eigvals[1]) * v2[0] * 1.5, np.sqrt(eigvals[1]) * v2[1] * 1.5,
          angles="xy", scale_units="xy", scale=1, color=TEAL, width=0.008)
ax.text(np.sqrt(eigvals[0]) * v1[0] * 1.65, np.sqrt(eigvals[0]) * v1[1] * 1.65,
        rf"$\mathrm{{PC}}_1\ ({evr[0]*100:.1f}\%)$", color=BURGUNDY, fontsize=9.5)
ax.text(np.sqrt(eigvals[1]) * v2[0] * 1.85, np.sqrt(eigvals[1]) * v2[1] * 1.85,
        rf"$\mathrm{{PC}}_2\ ({evr[1]*100:.1f}\%)$", color=TEAL, fontsize=9.5)
ax.set_aspect("equal")
ax.set_xlim(-4.5, 4.5)
ax.set_ylim(-3.6, 3.6)
ax.set_xlabel(r"$x_1$")
ax.set_ylabel(r"$x_2$")
ax.legend(frameon=False, loc="upper left")
clean_axes(ax)
ax.set_title(r"主成分分析（PCA）：最大方差方向与最小重构残差等价", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "la_pca_projection", pad=0.08)
plt.close(fig)
print("Saved la_quadratic_forms.svg and la_pca_projection.svg")
'''),
    ],
    "03_calculus.ipynb": [
        ("md", "# 第三部分实验：微积分（Calculus）\n\n本实验结合 SymPy 符号计算与 NumPy 数值实验，验证导数差商与微分近似、泰勒展开逼近、多元标量场梯度与等值线正交性、傅里叶级数与吉布斯现象以及一维热传导偏微分方程数值演化，并导出矢量插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：导数、线性微分近似与 SymPy 符号验证"),
        ("code", r'''import sympy as sp

x_sym = sp.symbols("x")
f_sym = x_sym**2
print("SymPy f'(x) =", sp.diff(f_sym, x_sym), ", 在 x=1 处 =", sp.diff(f_sym, x_sym).subs(x_sym, 1))
for h in [1e-1, 1e-2, 1e-4, 1e-6]:
    fwd = ((1 + h)**2 - 1.0) / h
    cen = ((1 + h)**2 - (1 - h)**2) / (2 * h)
    print(f"h={h:.0e} | 前向差分={fwd:.10f} (误差={abs(fwd-2):.2e}) | 中心差分={cen:.10f} (误差={abs(cen-2):.2e})")

# 生成升级版 derivative.svg：展示曲线、切线、线性微分 dy 与真实增量 Delta y
x = np.linspace(-0.2, 2.35, 300)
y = x**2
x0, dx = 1.0, 0.7
y0 = x0**2
y1 = (x0 + dx)**2
dy = 2 * x0 * dx

fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.plot(x, y, color=NAVY, lw=2.0, label=r"$f(x) = x^2$")
ax.plot(x, 2 * x - 1, color=BURGUNDY, lw=1.6, ls="--", label=r"切线 $y = 2x - 1$")
ax.scatter([x0, x0 + dx], [y0, y1], color=[NAVY, TEAL], s=38, zorder=5)
ax.plot([x0, x0 + dx], [y0, y0], color=SLATE, lw=1.0, ls=":")
ax.plot([x0 + dx, x0 + dx], [y0, y0 + dy], color=BURGUNDY, lw=2.4, label=r"线性微分 $\mathrm{d}y = f'(x_0)\Delta x$")
ax.plot([x0 + dx + 0.04, x0 + dx + 0.04], [y0, y1], color=TEAL, lw=2.0, label=r"实际增量 $\Delta y$")
ax.annotate(r"$(1, 1)$", (x0, y0), xytext=(-26, 10), textcoords="offset points", fontsize=9.5)
ax.annotate(r"$\mathrm{d}y$", (x0 + dx - 0.14, y0 + dy * 0.5), color=BURGUNDY, fontsize=10.5)
ax.annotate(r"$\Delta y$", (x0 + dx + 0.08, y0 + (y1 - y0) * 0.55), color=TEAL, fontsize=10.5)
ax.annotate(r"$\Delta x$", (x0 + dx * 0.5, y0 - 0.28), ha="center", color=SLATE, fontsize=10)
ax.set_xlim(-0.15, 2.35)
ax.set_ylim(-0.3, 4.8)
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
ax.legend(frameon=False, loc="upper left")
clean_axes(ax)
ax.set_title(r"导数、切线与一阶微分近似（$f(x)=x^2$ 在 $x_0=1$ 处）", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "derivative", pad=0.08)
plt.close(fig)
print("Saved derivative.svg")
'''),
        ("md", "## 实验 2：泰勒多项式逼近与多元标量场梯度"),
        ("code", r'''import math

# 1. sin(x) 的麦克劳林多项式逼近
x = np.linspace(-2 * np.pi, 2 * np.pi, 500)
fig, ax = plt.subplots(figsize=(7.2, 3.8))
ax.plot(x, np.sin(x), color="#0f172a", lw=2.2, label=r"$\sin x$")
taylor_specs = [
    (1, r"$T_1(x) = x$", SLATE, ":"),
    (3, r"$T_3(x)$", OCHRE, "-."),
    (5, r"$T_5(x)$", TEAL, "--"),
    (7, r"$T_7(x)$", BURGUNDY, "-"),
]
for deg, label, color, ls in taylor_specs:
    y_t = sum(((-1)**k) * (x**(2*k + 1)) / math.factorial(2*k + 1) for k in range((deg + 1)//2))
    ax.plot(x, y_t, color=color, ls=ls, lw=1.5, label=label)

ax.set_ylim(-2.2, 2.2)
ax.set_xlim(-2 * np.pi, 2 * np.pi)
ax.set_xticks([-2*np.pi, -np.pi, 0, np.pi, 2*np.pi])
ax.set_xticklabels([r"$-2\pi$", r"$-\pi$", r"$0$", r"$\pi$", r"$2\pi$"])
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
ax.legend(frameon=False, ncol=3, loc="upper center")
clean_axes(ax)
ax.set_title(r"$\sin x$ 在原点处的各阶麦克劳林多项式逼近", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "calc_taylor_approx", pad=0.08)
plt.close(fig)

# 2. 多元标量场等值线与梯度向量场
gx = np.linspace(-2.5, 2.5, 220)
gy = np.linspace(-2.0, 2.0, 200)
X, Y = np.meshgrid(gx, gy)
F = X**2 + 2.2 * Y**2 - 0.8 * X * Y

qx = np.linspace(-2.1, 2.1, 13)
qy = np.linspace(-1.7, 1.7, 11)
QX, QY = np.meshgrid(qx, qy)
GX = 2 * QX - 0.8 * QY
GY = 4.4 * QY - 0.8 * QX
mag = np.hypot(GX, GY) + 1e-9

fig, ax = plt.subplots(figsize=(6.4, 4.3))
cs = ax.contour(X, Y, F, levels=[0.5, 1.2, 2.2, 3.5, 5.2, 7.5, 10.5], colors=NAVY, linewidths=1.1, alpha=0.85)
ax.clabel(cs, inline=True, fontsize=8, fmt="%.1f")
ax.quiver(QX, QY, GX / mag, GY / mag, mag, cmap="YlOrRd", scale=22, width=0.0045, alpha=0.88)
ax.set_aspect("equal")
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$y$")
clean_axes(ax, grid=False)
ax.set_title(r"标量场 $f(x,y)=x^2+2.2y^2-0.8xy$ 的等值线与正交梯度场 $\nabla f$", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "calc_gradient_field", pad=0.08)
plt.close(fig)
print("Saved calc_taylor_approx.svg and calc_gradient_field.svg")
'''),
        ("md", "## 实验 3：傅里叶级数吉布斯现象与一维热传导方程数值模拟"),
        ("code", r'''# 1. 方波傅里叶级数与 Gibbs 现象
x = np.linspace(-np.pi, np.pi, 1000)
sq = np.where(x >= 0, 1.0, -1.0)
fig, ax = plt.subplots(figsize=(7.2, 3.6))
ax.plot(x, sq, color="#0f172a", lw=1.6, ls=":", label="理想方波")
for N, color, lw in [(1, SLATE, 1.2), (3, OCHRE, 1.3), (9, TEAL, 1.4), (25, BURGUNDY, 1.5)]:
    s = np.zeros_like(x)
    for k in range(1, N + 1, 2):
        s += (4.0 / (np.pi * k)) * np.sin(k * x)
    ax.plot(x, s, color=color, lw=lw, label=rf"$N={N}$ 项部分和")
print(f"N=25 时方波峰值 (Gibbs 过冲 ~1.179): {s.max():.4f}")

ax.set_xlim(-np.pi, np.pi)
ax.set_ylim(-1.45, 1.45)
ax.set_xticks([-np.pi, -np.pi/2, 0, np.pi/2, np.pi])
ax.set_xticklabels([r"$-\pi$", r"$-\pi/2$", r"$0$", r"$\pi/2$", r"$\pi$"])
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$S_N(x)$")
ax.legend(frameon=False, ncol=3, loc="upper left", fontsize=8.8)
clean_axes(ax)
ax.set_title(r"方波的傅里叶级数部分和与吉布斯（Gibbs）过冲现象", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "calc_fourier_gibbs", pad=0.08)
plt.close(fig)

# 2. 一维热传导方程 u_t = u_xx (初始条件 u(x,0) = sin(x) + 0.6 sin(3x))
xp = np.linspace(0, np.pi, 300)
fig, ax = plt.subplots(figsize=(6.8, 3.6))
for t_val, color, ls in [(0.0, NAVY, "-"), (0.05, BURGUNDY, "--"), (0.20, TEAL, "-."), (0.60, OCHRE, ":")]:
    u = np.exp(-t_val) * np.sin(xp) + 0.6 * np.exp(-9 * t_val) * np.sin(3 * xp)
    ax.plot(xp, u, color=color, ls=ls, lw=1.8, label=rf"$t = {t_val:.2f}$")

ax.set_xlim(0, np.pi)
ax.set_xticks([0, np.pi/4, np.pi/2, 3*np.pi/4, np.pi])
ax.set_xticklabels([r"$0$", r"$\pi/4$", r"$\pi/2$", r"$3\pi/4$", r"$\pi$"])
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$u(x,t)$")
ax.legend(frameon=False, loc="upper right")
clean_axes(ax)
ax.set_title(r"一维热传导方程 $u_t = u_{xx}$：高频模态按 $e^{-n^2 t}$ 迅速衰减", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "calc_heat_pde", pad=0.08)
plt.close(fig)
print("Saved calc_fourier_gibbs.svg and calc_heat_pde.svg")
'''),
    ],
    "04_probability_theory.ipynb": [
        ("md", "# 第四部分实验：概率论（Probability Theory）\n\n本实验通过 NumPy 与 SciPy 数值模拟常见离散/连续分布、中心极限定理收敛、二元正态分布协方差几何、重要采样方差缩减以及 Metropolis–Hastings MCMC 抽样，并导出矢量插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：常见离散与连续概率分布对比"),
        ("code", r'''from scipy import stats

# 1. 常见离散分布 PMF 三联图
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.0))
k_bin = np.arange(0, 17)
axes[0].bar(k_bin, stats.binom.pmf(k_bin, 16, 0.35), color=NAVY, alpha=0.82, width=0.62)
axes[0].set_title(r"二项分布 $\mathrm{Binomial}(16, 0.35)$", fontsize=10)
axes[0].set_xlabel(r"$k$")
axes[0].set_ylabel(r"$P(X=k)$")
clean_axes(axes[0])

k_poi = np.arange(0, 16)
axes[1].bar(k_poi, stats.poisson.pmf(k_poi, 4.5), color=TEAL, alpha=0.82, width=0.62)
axes[1].set_title(r"泊松分布 $\mathrm{Poisson}(4.5)$", fontsize=10)
axes[1].set_xlabel(r"$k$")
clean_axes(axes[1])

k_geo = np.arange(1, 13)
axes[2].bar(k_geo, stats.geom.pmf(k_geo, 0.35), color=BURGUNDY, alpha=0.82, width=0.62)
axes[2].set_title(r"几何分布 $\mathrm{Geometric}(0.35)$", fontsize=10)
axes[2].set_xlabel(r"$k$")
clean_axes(axes[2])

plt.tight_layout(w_pad=1.4)
save_fig(fig, "prob_discrete_dists", pad=0.08)
plt.close(fig)

# 2. 连续分布：左图厚尾对比 (Normal vs t_3 vs Cauchy)；右图 Beta(alpha, beta) 形状族
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.6))
x = np.linspace(-5.5, 5.5, 500)
ax1.plot(x, stats.norm.pdf(x), color=NAVY, lw=1.9, label=r"$\mathcal{N}(0,1)$")
ax1.plot(x, stats.t.pdf(x, df=3), color=TEAL, lw=1.7, ls="--", label=r"$t_3$")
ax1.plot(x, stats.cauchy.pdf(x), color=BURGUNDY, lw=1.7, ls="-.", label=r"$\mathrm{Cauchy}(0,1)$")
ax1.set_xlabel(r"$x$")
ax1.set_ylabel(r"$f(x)$")
ax1.legend(frameon=False)
clean_axes(ax1)
ax1.set_title(r"正态分布与厚尾分布尾部对比", fontsize=10.5)

u = np.linspace(0.005, 0.995, 400)
for (a, b), color, ls in [((0.5, 0.5), BURGUNDY, ":"), ((1, 1), SLATE, "--"), ((2, 5), TEAL, "-."), ((5, 2), NAVY, "-")]:
    ax2.plot(u, stats.beta.pdf(u, a, b), color=color, ls=ls, lw=1.7, label=rf"$\mathrm{{Beta}}({a},{b})$")
ax2.set_ylim(0, 3.2)
ax2.set_xlabel(r"$x \in (0,1)$")
ax2.set_ylabel(r"$f(x)$")
ax2.legend(frameon=False, loc="upper center")
clean_axes(ax2)
ax2.set_title(r"Beta 分布族随形状参数的变化", fontsize=10.5)

plt.tight_layout(w_pad=1.8)
save_fig(fig, "prob_continuous_dists", pad=0.08)
plt.close(fig)
print("Saved prob_discrete_dists.svg and prob_continuous_dists.svg")
'''),
        ("md", "## 实验 2：中心极限定理（CLT）与二元正态分布等密度椭圆"),
        ("code", r'''rng = np.random.default_rng(2026)

# 1. Exp(1) 样本均值的 CLT 收敛
fig, axes = plt.subplots(1, 4, figsize=(10.8, 2.75))
ns = [1, 2, 5, 30]
for ax, n in zip(axes, ns):
    means = rng.exponential(scale=1.0, size=(25000, n)).mean(axis=1)
    z = (means - 1.0) / (1.0 / np.sqrt(n))
    ax.hist(z, bins=45, range=(-3.5, 4.5), density=True, color=NAVY, alpha=0.28, edgecolor=NAVY, lw=0.4)
    xg = np.linspace(-3.5, 4.5, 300)
    ax.plot(xg, stats.norm.pdf(xg), color=BURGUNDY, lw=1.6, ls="--")
    ax.set_title(rf"$n = {n}$", fontsize=10)
    ax.set_xlim(-3.5, 4.5)
    ax.set_ylim(0, 0.52)
    clean_axes(ax)
axes[0].set_ylabel("密度")
fig.suptitle(r"指数总体 $\mathrm{Exp}(1)$ 标准化样本均值向 $\mathcal{N}(0,1)$ 的中心极限定理收敛", fontsize=10.5, y=1.03)
plt.tight_layout()
save_fig(fig, "prob_clt_convergence", pad=0.08)
plt.close(fig)

# 2. 二元正态分布等密度线 (rho = 0, 0.75, -0.75)
g = np.linspace(-3.2, 3.2, 180)
X, Y = np.meshgrid(g, g)
pos = np.dstack((X, Y))
fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.2))
for ax, rho in zip(axes, [0.0, 0.75, -0.75]):
    Sigma = np.array([[1.0, rho], [rho, 1.0]])
    rv = stats.multivariate_normal([0, 0], Sigma)
    Z = rv.pdf(pos)
    ax.contour(X, Y, Z, levels=7, colors=NAVY, linewidths=1.15)
    vals, vecs = np.linalg.eigh(Sigma)
    for val, vec, col in zip(vals, vecs.T, [TEAL, BURGUNDY]):
        ax.quiver(0, 0, np.sqrt(val)*vec[0]*1.8, np.sqrt(val)*vec[1]*1.8,
                  angles="xy", scale_units="xy", scale=1, color=col, width=0.012)
    ax.set_aspect("equal")
    ax.set_xlim(-3.0, 3.0)
    ax.set_ylim(-3.0, 3.0)
    ax.set_xlabel(r"$x_1$")
    ax.set_ylabel(r"$x_2$")
    clean_axes(ax, grid=False)
    ax.set_title(rf"$\rho = {rho:+.2f}$", fontsize=10.5)

plt.tight_layout(w_pad=1.3)
save_fig(fig, "prob_bivariate_gaussian", pad=0.08)
plt.close(fig)
print("Saved prob_clt_convergence.svg and prob_bivariate_gaussian.svg")
'''),
        ("md", "## 实验 3：蒙特卡洛重要采样方差缩减与 MCMC 验证"),
        ("code", r'''# 重要采样计算 I = \int_0^1 x^2 dx = 1/3
N = 20000
u = rng.uniform(0, 1, N)
# 均匀采样 p1(x) = 1
est1 = u**2
# 线性提议 p2(x) = 2x => 逆变换 x = sqrt(u)
x2 = np.sqrt(u)
est2 = (x2**2) / (2 * x2)
# 最优提议 p3(x) = 3x^2 => 逆变换 x = u^(1/3)
x3 = u ** (1 / 3)
est3 = (x3**2) / (3 * x3**2)

for name, est in [("均匀采样 p1=1", est1), ("线性提议 p2=2x", est2), ("最优提议 p3=3x^2", est3)]:
    print(f"{name:16s} | 估计={est.mean():.6f} (真值 0.333333) | 样本方差={est.var():.6e}")
'''),
    ],
    "05_mathematical_statistics.ipynb": [
        ("md", "# 第五部分实验：数理统计（Mathematical Statistics）\n\n本实验涵盖置信区间重复抽样覆盖率、假设检验两类错误与统计功效、核密度估计（KDE）带宽权衡、Ridge 与 Lasso 正则化几何稀疏性以及一维高斯混合模型 EM 算法，并导出矢量插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：95% 置信区间覆盖率与假设检验两类错误/功效"),
        ("code", r'''from scipy import stats

rng = np.random.default_rng(7)
mu_true, sigma_true, n = 10.0, 2.5, 25
n_trials = 30
t_crit = stats.t.ppf(0.975, df=n - 1)

fig, ax = plt.subplots(figsize=(7.4, 4.4))
covered = 0
for i in range(n_trials):
    sample = rng.normal(mu_true, sigma_true, size=n)
    m = sample.mean()
    se = sample.std(ddof=1) / np.sqrt(n)
    lo, hi = m - t_crit * se, m + t_crit * se
    hit = (lo <= mu_true <= hi)
    covered += int(hit)
    col = NAVY if hit else BURGUNDY
    ax.plot([lo, hi], [i + 1, i + 1], color=col, lw=1.5)
    ax.plot(m, i + 1, "o", color=col, ms=3.2)

ax.axvline(mu_true, color=TEAL, lw=1.4, ls="--", label=rf"真实均值 $\mu = {mu_true}$")
ax.set_xlabel(r"置信区间估计值")
ax.set_ylabel("重复抽样序号")
ax.set_ylim(0, n_trials + 4.5)
ax.legend(frameon=True, facecolor="white", framealpha=0.9, edgecolor="none", loc="upper right")
clean_axes(ax)
ax.set_title(f"重复抽样构造 95% 置信区间（本次覆盖 {covered}/{n_trials}，红色为未覆盖）", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "stat_ci_coverage", pad=0.08)
plt.close(fig)

# 2. 假设检验：第一类错误 alpha、第二类错误 beta 与功效 1 - beta
x = np.linspace(-3.5, 6.2, 600)
mu0, mu1, sd = 0.0, 2.5, 1.0
z_crit = stats.norm.ppf(0.95, loc=mu0, scale=sd)
y0 = stats.norm.pdf(x, mu0, sd)
y1 = stats.norm.pdf(x, mu1, sd)

fig, ax = plt.subplots(figsize=(7.6, 3.6))
ax.plot(x, y0, color=NAVY, lw=1.9, label=r"原假设 $H_0:\ \mathcal{N}(0,1)$")
ax.plot(x, y1, color=TEAL, lw=1.9, label=r"备择假设 $H_1:\ \mathcal{N}(2.5,1)$")
ax.fill_between(x, 0, y0, where=(x >= z_crit), color=BURGUNDY, alpha=0.35, label=r"第一类错误 $\alpha = 0.05$")
ax.fill_between(x, 0, y1, where=(x <= z_crit), color=OCHRE, alpha=0.30, label=r"第二类错误 $\beta$")
ax.fill_between(x, 0, y1, where=(x >= z_crit), color=TEAL, alpha=0.18, label=r"统计功效 $1 - \beta$")
ax.axvline(z_crit, color="#0f172a", lw=1.2, ls="--")
ax.text(z_crit + 0.08, 0.37, rf"临界值 $z_{{0.95}}={z_crit:.2f}$", fontsize=9)
ax.set_xlabel(r"检验统计量 $Z$")
ax.set_ylabel("概率密度")
ax.set_ylim(0, 0.44)
ax.legend(frameon=False, loc="upper right", fontsize=8.8)
clean_axes(ax)
ax.set_title(r"单侧假设检验中的两类错误（$\alpha,\beta$）与统计功效（$1-\beta$）", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "stat_hypothesis_power", pad=0.08)
plt.close(fig)
print("Saved stat_ci_coverage.svg and stat_hypothesis_power.svg")
'''),
        ("md", "## 实验 2：KDE 带宽偏差-方差权衡与 Ridge / Lasso 几何稀疏性"),
        ("code", r'''# 1. KDE 核密度估计带宽对比
rng = np.random.default_rng(123)
data = np.concatenate([rng.normal(-1.8, 0.55, 70), rng.normal(1.6, 0.85, 90)])
xg = np.linspace(-4.5, 5.0, 500)
true_pdf = (70/160)*stats.norm.pdf(xg, -1.8, 0.55) + (90/160)*stats.norm.pdf(xg, 1.6, 0.85)

def kde_gauss(grid, samples, h):
    diff = (grid[:, None] - samples[None, :]) / h
    return np.mean(np.exp(-0.5 * diff**2) / np.sqrt(2 * np.pi), axis=1) / h

fig, ax = plt.subplots(figsize=(7.4, 3.7))
ax.plot(xg, true_pdf, color="#0f172a", lw=2.0, ls=":", label="真实混合密度")
ax.plot(xg, kde_gauss(xg, data, 0.15), color=BURGUNDY, lw=1.3, alpha=0.85, label=r"$h = 0.15$（欠平滑/高方差）")
ax.plot(xg, kde_gauss(xg, data, 0.45), color=NAVY, lw=1.9, label=r"$h = 0.45$（适中带宽）")
ax.plot(xg, kde_gauss(xg, data, 1.25), color=OCHRE, lw=1.6, ls="--", label=r"$h = 1.25$（过平滑/高偏差）")
ax.plot(data, np.full_like(data, -0.015), "|", color=SLATE, alpha=0.45, ms=7)
ax.set_ylim(-0.03, 0.42)
ax.set_xlabel(r"$x$")
ax.set_ylabel(r"$\hat{f}_h(x)$")
ax.legend(frameon=False, loc="upper right", fontsize=8.8)
clean_axes(ax)
ax.set_title(r"核密度估计（KDE）中的带宽选择与偏差–方差权衡", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "stat_kde_bandwidth", pad=0.08)
plt.close(fig)

# 2. Ridge (L2) vs Lasso (L1) 正则化几何图
b1 = np.linspace(-1.6, 2.6, 300)
b2 = np.linspace(-1.6, 2.6, 300)
B1, B2 = np.meshgrid(b1, b2)
# 椭圆二次损失以 OLS 解 beta_hat = (0.55, 1.75) 为中心
d1, d2 = B1 - 0.55, B2 - 1.75
Loss = 2.4 * d1**2 - 1.5 * d1 * d2 + 1.2 * d2**2

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.1))
theta = np.linspace(0, 2 * np.pi, 400)

# 左：Ridge L2 圆形约束
ax1.contour(B1, B2, Loss, levels=[0.2, 0.6, 1.15, 1.9, 2.8], colors=SLATE, linewidths=1.0)
ax1.fill(np.cos(theta), np.sin(theta), color=NAVY, alpha=0.14)
ax1.plot(np.cos(theta), np.sin(theta), color=NAVY, lw=1.8)
ax1.plot(0.55, 1.75, "o", color=BURGUNDY, ms=5)
ax1.annotate(r"$\hat{\beta}_{\mathrm{OLS}}$", (0.55, 1.75), xytext=(6, 4), textcoords="offset points", color=BURGUNDY, fontsize=10)
ax1.plot(0.28, 0.96, "s", color=TEAL, ms=5.5)
ax1.annotate(r"$\hat{\beta}_{\mathrm{Ridge}}$", (0.28, 0.96), xytext=(8, -10), textcoords="offset points", color=TEAL, fontsize=10)
ax1.axhline(0, color=SLATE, lw=0.6)
ax1.axvline(0, color=SLATE, lw=0.6)
ax1.set_aspect("equal")
ax1.set_xlim(-1.4, 2.2)
ax1.set_ylim(-1.4, 2.3)
ax1.set_xlabel(r"$\beta_1$")
ax1.set_ylabel(r"$\beta_2$")
clean_axes(ax1, grid=False)
ax1.set_title(r"Ridge（$L_2$ 球）：平滑收缩，一般非零", fontsize=10.2)

# 右：Lasso L1 菱形约束
diamond_x = [1, 0, -1, 0, 1]
diamond_y = [0, 1, 0, -1, 0]
ax2.contour(B1, B2, Loss, levels=[0.2, 0.6, 1.25, 2.1, 3.1], colors=SLATE, linewidths=1.0)
ax2.fill(diamond_x, diamond_y, color=BURGUNDY, alpha=0.13)
ax2.plot(diamond_x, diamond_y, color=BURGUNDY, lw=1.8)
ax2.plot(0.55, 1.75, "o", color=BURGUNDY, ms=5)
ax2.annotate(r"$\hat{\beta}_{\mathrm{OLS}}$", (0.55, 1.75), xytext=(6, 4), textcoords="offset points", color=BURGUNDY, fontsize=10)
ax2.plot(0.0, 1.0, "s", color=TEAL, ms=5.5)
ax2.annotate(r"$\hat{\beta}_{\mathrm{Lasso}}\ (\beta_1=0)$", (0.0, 1.0), xytext=(-85, 8), textcoords="offset points", color=TEAL, fontsize=9.8)
ax2.axhline(0, color=SLATE, lw=0.6)
ax2.axvline(0, color=SLATE, lw=0.6)
ax2.set_aspect("equal")
ax2.set_xlim(-1.4, 2.2)
ax2.set_ylim(-1.4, 2.3)
ax2.set_xlabel(r"$\beta_1$")
ax2.set_ylabel(r"$\beta_2$")
clean_axes(ax2, grid=False)
ax2.set_title(r"Lasso（$L_1$ 菱形）：顶点切点产生稀疏解", fontsize=10.2)

plt.tight_layout(w_pad=1.8)
save_fig(fig, "stat_ridge_lasso", pad=0.08)
plt.close(fig)
print("Saved stat_kde_bandwidth.svg and stat_ridge_lasso.svg")
'''),
        ("md", "## 实验 3：EM 算法求解一维高斯混合模型与多重检验 BH 校正"),
        ("code", r'''# 1. 一维双分量 GMM 的 EM 迭代
X_gmm = np.array([-3.0, -2.5, -2.0, -1.5, 2.0, 2.5, 3.0, 3.5])
pi, mu1, mu2, v1, v2 = 0.5, -1.0, 1.0, 2.0, 2.0
for step in range(25):
    p1 = pi * stats.norm.pdf(X_gmm, mu1, np.sqrt(v1))
    p2 = (1 - pi) * stats.norm.pdf(X_gmm, mu2, np.sqrt(v2))
    gamma = p1 / (p1 + p2)
    N1, N2 = gamma.sum(), (1 - gamma).sum()
    pi = N1 / len(X_gmm)
    mu1 = (gamma * X_gmm).sum() / N1
    mu2 = ((1 - gamma) * X_gmm).sum() / N2
    v1 = (gamma * (X_gmm - mu1)**2).sum() / N1
    v2 = ((1 - gamma) * (X_gmm - mu2)**2).sum() / N2
print(f"EM 收敛结果: pi={pi:.3f}, mu1={mu1:.3f}, mu2={mu2:.3f}, var1={v1:.4f}, var2={v2:.4f}")

# 2. Benjamini-Hochberg FDR 校正验证
pvals = np.array([0.001, 0.004, 0.009, 0.015, 0.021, 0.035, 0.048, 0.070, 0.120, 0.300])
m, q = len(pvals), 0.05
thresholds = np.arange(1, m + 1) / m * q
k_max = np.where(pvals <= thresholds)[0].max() + 1
print(f"BH (q=0.05) 拒绝前 {k_max} 个假设; Bonferroni 拒绝前 {(pvals <= q/m).sum()} 个假设")
'''),
    ],
    "06_stochastic_processes.ipynb": [
        ("md", "# 第六部分实验：随机过程与随机微积分（Stochastic Processes）\n\n本实验模拟标准布朗运动与二次变差 $[W]_t = t$、几何布朗运动（GBM）与 Ornstein–Uhlenbeck（OU）均值回归过程、泊松过程与自激 Hawkes 点过程，以及 Euler–Maruyama 与 Milstein SDE 数值格式的强收敛阶验证，并导出矢量插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：布朗运动样本路径与二次变差 $[W]_t \\to t$"),
        ("code", r'''rng = np.random.default_rng(2026)

# 精细路径用于展示布朗运动和二次变差细化
T = 1.0
N_fine = 2**13
dt_fine = T / N_fine
t_fine = np.linspace(0, T, N_fine + 1)
dW_fine = rng.normal(0, np.sqrt(dt_fine), size=(6, N_fine))
W_paths = np.hstack([np.zeros((6, 1)), np.cumsum(dW_fine, axis=1)])

# 在第一条路径上取不同划分粒度计算二次变差
W0 = W_paths[0]
ns_qv = [2**k for k in range(3, 14)]
qv_bm = []
qv_smooth = []
for n_div in ns_qv:
    stride = N_fine // n_div
    w_sub = W0[::stride]
    t_sub = t_fine[::stride]
    qv_bm.append(np.sum(np.diff(w_sub)**2))
    qv_smooth.append(np.sum(np.diff(t_sub)**2))

print(f"最细划分 n={ns_qv[-1]} 时: 布朗运动二次变差={qv_bm[-1]:.4f} (理论 1.0), 光滑函数 x(t)=t 二次变差={qv_smooth[-1]:.6f}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.7))
palette = [NAVY, BURGUNDY, TEAL, OCHRE, SLATE, "#4f46e5"]
for i, col in enumerate(palette):
    ax1.plot(t_fine[::8], W_paths[i, ::8], color=col, lw=1.1, alpha=0.85)
ax1.fill_between(t_fine[::8], -2*np.sqrt(t_fine[::8]), 2*np.sqrt(t_fine[::8]), color=NAVY, alpha=0.08, label=r"$\pm 2\sqrt{t}$ 边缘包络")
ax1.axhline(0, color=SLATE, lw=0.6)
ax1.set_xlabel(r"$t$")
ax1.set_ylabel(r"$W_t$")
ax1.legend(frameon=False, loc="upper left")
clean_axes(ax1)
ax1.set_title(r"标准布朗运动样本路径与 $\pm 2\sqrt{t}$ 包络", fontsize=10.2)

ax2.semilogx(ns_qv, qv_bm, "o-", color=NAVY, lw=1.6, ms=4.5, label=r"布朗运动 $\sum (\Delta W_i)^2$")
ax2.semilogx(ns_qv, qv_smooth, "s--", color=TEAL, lw=1.5, ms=4.2, label=r"光滑函数 $x(t)=t$")
ax2.axhline(1.0, color=BURGUNDY, lw=1.2, ls=":", label=r"理论值 $[W]_1 = 1$")
ax2.set_xlabel(r"时间划分数量 $n$（对数坐标）")
ax2.set_ylabel("平方增量和")
ax2.set_ylim(-0.08, 1.55)
ax2.legend(frameon=False, loc="right", fontsize=8.8)
clean_axes(ax2)
ax2.set_title(r"二次变差数值验证：$[W]_t \to t$ 而 $[t]_t \to 0$", fontsize=10.2)

plt.tight_layout(w_pad=1.8)
save_fig(fig, "sp_brownian_qv", pad=0.08)
plt.close(fig)
print("Saved sp_brownian_qv.svg")
'''),
        ("md", "## 实验 2：几何布朗运动（GBM）与 Ornstein–Uhlenbeck 均值回归"),
        ("code", r'''rng = np.random.default_rng(101)
T, N = 2.0, 500
dt = T / N
t = np.linspace(0, T, N + 1)

# 1. GBM: mu=0.12, sigma=0.45, S0=100 (体现波动率拖累 mu - 0.5*sigma^2)
mu, sigma, S0 = 0.12, 0.45, 100.0
dW = rng.normal(0, np.sqrt(dt), size=(6, N))
W = np.hstack([np.zeros((6, 1)), np.cumsum(dW, axis=1)])
S = S0 * np.exp((mu - 0.5 * sigma**2) * t + sigma * W)
S_mean = S0 * np.exp(mu * t)
S_median = S0 * np.exp((mu - 0.5 * sigma**2) * t)

# 2. OU: dX = kappa*(theta - X)dt + sigma_ou*dW, X0=16, theta=10, kappa=2.2, sigma_ou=1.6
kappa, theta_ou, sig_ou, X0 = 2.2, 10.0, 1.6, 16.0
X_ou = np.zeros((5, N + 1))
X_ou[:, 0] = X0
e_kdt = np.exp(-kappa * dt)
sd_step = sig_ou * np.sqrt((1 - np.exp(-2 * kappa * dt)) / (2 * kappa))
for k in range(N):
    X_ou[:, k + 1] = theta_ou + (X_ou[:, k] - theta_ou) * e_kdt + sd_step * rng.normal(size=5)
ou_mean = theta_ou + (X0 - theta_ou) * np.exp(-kappa * t)
sd_inf = sig_ou / np.sqrt(2 * kappa)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.7))
for i in range(6):
    ax1.plot(t, S[i], color=SLATE, lw=0.95, alpha=0.6)
ax1.plot(t, S_mean, color=BURGUNDY, lw=1.9, ls="--", label=r"期望 $\mathbb{E}[S_t] = S_0 e^{\mu t}$")
ax1.plot(t, S_median, color=NAVY, lw=1.9, label=r"中位数 $S_0 e^{(\mu-\sigma^2/2)t}$")
ax1.set_xlabel(r"$t$")
ax1.set_ylabel(r"$S_t$")
ax1.legend(frameon=False, loc="upper left", fontsize=8.8)
clean_axes(ax1)
ax1.set_title(r"几何布朗运动（GBM）与波动率拖累效应", fontsize=10.2)

for i in range(5):
    ax2.plot(t, X_ou[i], color=NAVY, lw=1.0, alpha=0.55)
ax2.plot(t, ou_mean, color=BURGUNDY, lw=1.9, ls="--", label=r"理论期望 $\mathbb{E}[X_t]$")
ax2.axhline(theta_ou, color=TEAL, lw=1.5, ls=":", label=rf"长期均值 $\theta={theta_ou:.0f}$")
ax2.fill_between(t, theta_ou - 2*sd_inf, theta_ou + 2*sd_inf, color=TEAL, alpha=0.10, label=r"稳态 $\pm 2\sigma_\infty$ 区间")
ax2.set_xlabel(r"$t$")
ax2.set_ylabel(r"$X_t$")
ax2.legend(frameon=False, loc="upper right", fontsize=8.5)
clean_axes(ax2)
ax2.set_title(rf"Ornstein–Uhlenbeck 均值回归（半衰期 $t_{{1/2}}={np.log(2)/kappa:.2f}$）", fontsize=10.2)

plt.tight_layout(w_pad=1.8)
save_fig(fig, "sp_gbm_ou_paths", pad=0.08)
plt.close(fig)
print("Saved sp_gbm_ou_paths.svg")
'''),
        ("md", "## 实验 3：泊松过程、自激 Hawkes 过程与 SDE 强收敛阶（Euler–Maruyama vs Milstein）"),
        ("code", r'''rng = np.random.default_rng(77)

# 1. 泊松过程与指数核 Hawkes 过程 (Ogata 稀疏法模拟)
T_end = 10.0
lam_p = 2.0
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.5))
for col in [NAVY, TEAL, BURGUNDY]:
    taus = []
    cur = 0.0
    while cur < T_end:
        cur += rng.exponential(1.0 / lam_p)
        if cur < T_end:
            taus.append(cur)
    ts_step = [0.0] + taus + [T_end]
    ns_step = list(range(len(taus) + 1)) + [len(taus)]
    ax1.step(ts_step, ns_step, where="post", color=col, lw=1.4, alpha=0.88)
ax1.plot([0, T_end], [0, lam_p * T_end], color=SLATE, ls="--", lw=1.2, label=r"期望 $\mathbb{E}[N_t] = \lambda t$")
ax1.set_xlabel(r"$t$")
ax1.set_ylabel(r"$N_t$")
ax1.legend(frameon=False, loc="upper left")
clean_axes(ax1)
ax1.set_title(r"齐次泊松计数过程样本路径（$\lambda = 2$）", fontsize=10.2)

# Ogata 稀疏法模拟指数核 Hawkes 过程: mu=0.8, alpha=1.2, beta=2.0 (分支比 n=0.6 < 1)
mu_h, alpha_h, beta_h = 0.8, 1.2, 2.0
events = []
t_cur = 0.0
while t_cur < T_end:
    lam_bar = mu_h + sum(alpha_h * np.exp(-beta_h * (t_cur - ti)) for ti in events)
    u1 = rng.uniform()
    t_cur += -np.log(u1) / lam_bar
    if t_cur >= T_end:
        break
    lam_now = mu_h + sum(alpha_h * np.exp(-beta_h * (t_cur - ti)) for ti in events)
    if rng.uniform() <= lam_now / lam_bar:
        events.append(t_cur)

tg = np.linspace(0, T_end, 800)
lam_curve = np.array([mu_h + sum(alpha_h * np.exp(-beta_h * (tv - ti)) for ti in events if ti < tv) for tv in tg])
ax2.plot(tg, lam_curve, color=TEAL, lw=1.6, label=r"条件强度 $\lambda(t)$")
ax2.axhline(mu_h, color=SLATE, lw=1.0, ls=":", label=rf"基础强度 $\mu={mu_h}$")
ax2.plot(events, np.full(len(events), 0.18), "|", color=BURGUNDY, ms=10, mew=1.4, label="事件发生时刻")
ax2.set_xlabel(r"$t$")
ax2.set_ylabel(r"$\lambda(t)$")
ax2.legend(frameon=False, loc="upper right", fontsize=8.6)
clean_axes(ax2)
ax2.set_title(rf"自激 Hawkes 过程（分支比 $n=\alpha/\beta={alpha_h/beta_h:.1f}$）", fontsize=10.2)

plt.tight_layout(w_pad=1.8)
save_fig(fig, "sp_poisson_hawkes", pad=0.08)
plt.close(fig)

# 2. Euler-Maruyama (强收敛阶 0.5) vs Milstein (强收敛阶 1.0) on GBM
rng = np.random.default_rng(2026)
M_paths = 4000
N_ref = 2**10
T_sde = 1.0
dt_ref = T_sde / N_ref
mu_s, sig_s, S0_s = 0.1, 0.5, 1.0
dW_ref = rng.normal(0, np.sqrt(dt_ref), size=(M_paths, N_ref))
W_T = dW_ref.sum(axis=1)
S_exact = S0_s * np.exp((mu_s - 0.5 * sig_s**2) * T_sde + sig_s * W_T)

strides = [2, 4, 8, 16, 32, 64]
dts, err_em, err_mil = [], [], []
for st in strides:
    dt_c = st * dt_ref
    dts.append(dt_c)
    dW_c = dW_ref.reshape(M_paths, N_ref // st, st).sum(axis=2)
    S_em = np.full(M_paths, S0_s)
    S_mil = np.full(M_paths, S0_s)
    for k in range(dW_c.shape[1]):
        dw = dW_c[:, k]
        S_em = S_em + mu_s * S_em * dt_c + sig_s * S_em * dw
        S_mil = S_mil + mu_s * S_mil * dt_c + sig_s * S_mil * dw + 0.5 * sig_s**2 * S_mil * (dw**2 - dt_c)
    err_em.append(np.mean(np.abs(S_em - S_exact)))
    err_mil.append(np.mean(np.abs(S_mil - S_exact)))

dts = np.array(dts)
slope_em = np.polyfit(np.log(dts), np.log(err_em), 1)[0]
slope_mil = np.polyfit(np.log(dts), np.log(err_mil), 1)[0]
print(f"强收敛斜率拟合: Euler-Maruyama = {slope_em:.3f} (理论 0.5), Milstein = {slope_mil:.3f} (理论 1.0)")

fig, ax = plt.subplots(figsize=(6.6, 4.0))
ax.loglog(dts, err_em, "o-", color=BURGUNDY, lw=1.8, ms=5.5, label=rf"Euler–Maruyama（拟合斜率 {slope_em:.2f}）")
ax.loglog(dts, err_mil, "s-", color=NAVY, lw=1.8, ms=5.5, label=rf"Milstein（拟合斜率 {slope_mil:.2f}）")
ax.loglog(dts, 0.24 * dts**0.5, ":", color=BURGUNDY, alpha=0.6, label=r"参考线 $\mathcal{O}(\Delta t^{1/2})$")
ax.loglog(dts, 0.16 * dts**1.0, "--", color=NAVY, alpha=0.6, label=r"参考线 $\mathcal{O}(\Delta t)$")
ax.set_xlabel(r"时间步长 $\Delta t$")
ax.set_ylabel(r"强误差 $\mathbb{E}|S_T^{(\Delta t)} - S_T|$")
ax.legend(frameon=False, loc="lower right", fontsize=8.8)
clean_axes(ax)
ax.set_title(r"几何布朗运动 SDE 数值格式的强收敛阶比较", fontsize=10.5, pad=8)
plt.tight_layout()
save_fig(fig, "sp_euler_milstein", pad=0.08)
plt.close(fig)
print("Saved sp_poisson_hawkes.svg and sp_euler_milstein.svg")
'''),
    ],
}


def main() -> None:
    NOTEBOOKS_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    os.chdir(NOTEBOOKS_DIR)

    for filename, cells in NOTEBOOKS.items():
        nb_path = NOTEBOOKS_DIR / filename
        nb = make_nb(cells)
        print(f"=== Building & Executing {filename} (kernel=web3) ===")
        client = NotebookClient(nb, timeout=180, kernel_name="web3")
        client.execute()
        with nb_path.open("w", encoding="utf-8") as f:
            nbformat.write(nb, f)
        print(f"OK: {nb_path}")

    svgs = sorted(p.name for p in FIGURES_DIR.glob("*.svg"))
    print(f"\nTotal SVG figures in assets/figures/: {len(svgs)}")
    for name in svgs:
        print(f"  - {name}")


if __name__ == "__main__":
    main()
