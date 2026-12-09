"""Build and execute companion Jupyter notebooks for Parts 7--20 in the web3 environment.

Generates 14 interactive numerical/symbolic notebooks (`07_abstract_algebra.ipynb` through
`20_financial_mathematics.ipynb`) and exports 28 publication-grade vector PDF figures into
`assets/figures/`.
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
    # =========================================================================
    # Part 7: 抽象代数
    # =========================================================================
    "07_abstract_algebra.ipynb": [
        ("md", "# 第七部分实验：抽象代数（Abstract Algebra）\n\n本实验对应第七部分内容，通过 Python 验证循环群与有限域 $\\mathbb{F}_4 = \\mathbb{F}_2[x]/(x^2+x+1)$ 的运算结构，以及实数域与有限域 $\\mathbb{F}_{17}$ 上的椭圆曲线群点加几何，并导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：模加法群 $\\mathbb{Z}_6$ 与有限域 $\\mathbb{F}_4$ 的凯莱运算表"),
        ("code", r'''z6_add = np.array([[(a + b) % 6 for b in range(6)] for a in range(6)])
# F_4 = F_2[x]/(x^2 + x + 1): 0, 1, alpha, alpha+1 编码为 0, 1, 2, 3
f4_labels = [r"$0$", r"$1$", r"$\alpha$", r"$\alpha+1$"]
f4_mul = np.array([
    [0, 0, 0, 0],
    [0, 1, 2, 3],
    [0, 2, 3, 1],
    [0, 3, 1, 2],
])
print("F_4 乘法群非零元素逆元验证:", {f4_labels[i]: f4_labels[np.where(f4_mul[i] == 1)[0][0]] for i in range(1, 4)})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 3.8))
im1 = ax1.imshow(z6_add, cmap="Blues", vmin=0, vmax=6)
ax1.set_xticks(range(6)); ax1.set_yticks(range(6))
ax1.set_title(r"循环群 $(\mathbb{Z}_6, +)$ 凯莱表", fontsize=10.5, pad=8)
for i in range(6):
    for j in range(6):
        ax1.text(j, i, str(z6_add[i, j]), ha="center", va="center",
                 color="white" if z6_add[i, j] >= 4 else "#0f172a", fontsize=10)

im2 = ax2.imshow(f4_mul, cmap="YlGnBu", vmin=0, vmax=4)
ax2.set_xticks(range(4)); ax2.set_yticks(range(4))
ax2.set_xticklabels(f4_labels); ax2.set_yticklabels(f4_labels)
ax2.set_title(r"有限域 $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2+x+1)$ 乘法表", fontsize=10.5, pad=8)
for i in range(4):
    for j in range(4):
        ax2.text(j, i, f4_labels[f4_mul[i, j]], ha="center", va="center",
                 color="white" if f4_mul[i, j] >= 3 else "#0f172a", fontsize=10)

plt.tight_layout(w_pad=2.0)
save_fig(fig, "alg_cayley_table_z6_f4")
plt.close(fig)
print("Saved alg_cayley_table_z6_f4.pdf")
'''),
        ("md", "## 实验 2：实数域与有限域 $\\mathbb{F}_{17}$ 上的椭圆曲线群"),
        ("code", r'''# 实椭圆曲线 y^2 = x^3 - x + 1 及点加 P=(-1,1), Q=(0,1) -> R=(1,1) -> P+Q=(1,-1)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.9))
xg = np.linspace(-1.45, 2.3, 600)
yg = np.linspace(-2.6, 2.6, 600)
X, Y = np.meshgrid(xg, yg)
Z = Y**2 - (X**3 - X + 1)
ax1.contour(X, Y, Z, levels=[0], colors=[NAVY], linewidths=2.0)
ax1.axhline(0, color=SLATE, lw=0.7); ax1.axvline(0, color=SLATE, lw=0.7)
# 割线 y = 1
ax1.plot([-1.35, 1.5], [1, 1], color=TEAL, ls="--", lw=1.3, label=r"割线 $PQ$")
ax1.plot([1, 1], [1, -1], color=OCHRE, ls=":", lw=1.4, label=r"关于 $x$ 轴反射")
pts = [(-1, 1, r"$P$", (-10, 8)), (0, 1, r"$Q$", (6, 8)),
       (1, 1, r"$-(P+Q)$", (6, 8)), (1, -1, r"$P+Q$", (6, -14))]
for px, py, lbl, ofs in pts:
    ax1.scatter([px], [py], color=BURGUNDY if lbl == r"$P+Q$" else NAVY, s=36, zorder=5)
    ax1.annotate(lbl, (px, py), xytext=ofs, textcoords="offset points", fontsize=9.5)
ax1.set_title(r"实椭圆曲线 $y^2 = x^3 - x + 1$ 几何点加", fontsize=10.5)
ax1.set_xlabel(r"$x$"); ax1.set_ylabel(r"$y$")
ax1.legend(frameon=False, fontsize=8.5, loc="lower right")
clean_axes(ax1)

# 有限域 E(F_17): y^2 = x^3 + 2x + 2 (mod 17)
p = 17
ec_pts = [(x, y) for x in range(p) for y in range(p) if (y*y - (x**3 + 2*x + 2)) % p == 0]
print(f"|E(F_17)| = {len(ec_pts) + 1} (含无穷远点 O)")
xs, ys = zip(*ec_pts)
ax2.scatter(xs, ys, color=TEAL, s=38, edgecolors=NAVY, linewidths=0.8, zorder=4)
ax2.set_xlim(-0.8, 16.8); ax2.set_ylim(-0.8, 16.8)
ax2.set_title(r"有限域椭圆曲线 $E(\mathbb{F}_{17}): y^2 \equiv x^3+2x+2$", fontsize=10.5)
ax2.set_xlabel(r"$x \in \mathbb{F}_{17}$"); ax2.set_ylabel(r"$y \in \mathbb{F}_{17}$")
clean_axes(ax2)

plt.tight_layout(w_pad=1.6)
save_fig(fig, "alg_elliptic_curve_group")
plt.close(fig)
print("Saved alg_elliptic_curve_group.pdf")
'''),
    ],

    # =========================================================================
    # Part 8: 数论
    # =========================================================================
    "08_number_theory.ipynb": [
        ("md", "# 第八部分实验：数论（Number Theory）\n\n本实验对应第八部分内容，数值验证素数定理 $\\pi(x) \\sim x/\\ln x \\sim \\operatorname{Li}(x)$、欧拉函数 $\\varphi(n)$ 的分布形态与模素数二次剩余（勒让德符号）规律，并导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：素数计数函数 $\\pi(x)$ 与素数定理渐近逼近"),
        ("code", r'''from scipy.special import expi

N = 20000
is_prime = np.ones(N + 1, dtype=bool)
is_prime[:2] = False
for k in range(2, int(N**0.5) + 1):
    if is_prime[k]:
        is_prime[k*k::k] = False
pi_x = np.cumsum(is_prime)
xs = np.arange(10, N + 1)
li_x = expi(np.log(xs)) - expi(np.log(2.0))
x_lnx = xs / np.log(xs)
print(f"x={N}: pi(x)={pi_x[N]}, x/ln(x)={x_lnx[-1]:.1f}, Li(x)={li_x[-1]:.1f}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.8))
ax1.plot(xs, pi_x[10:], color=NAVY, lw=1.9, label=r"$\pi(x)$")
ax1.plot(xs, li_x, color=BURGUNDY, ls="--", lw=1.4, label=r"$\operatorname{Li}(x)$")
ax1.plot(xs, x_lnx, color=TEAL, ls=":", lw=1.5, label=r"$x/\ln x$")
ax1.set_title(r"素数计数函数 $\pi(x)$ 与渐近近似", fontsize=10.5)
ax1.set_xlabel(r"$x$"); ax1.set_ylabel(r"素数个数")
ax1.legend(frameon=False, fontsize=9)
clean_axes(ax1)

ax2.plot(xs, pi_x[10:] / x_lnx, color=TEAL, lw=1.5, label=r"$\pi(x)/(x/\ln x)$")
ax2.plot(xs, pi_x[10:] / li_x, color=BURGUNDY, lw=1.5, label=r"$\pi(x)/\operatorname{Li}(x)$")
ax2.axhline(1.0, color=SLATE, ls="--", lw=0.9)
ax2.set_ylim(0.95, 1.20)
ax2.set_title(r"相对比值收敛至 $1$", fontsize=10.5)
ax2.set_xlabel(r"$x$"); ax2.set_ylabel(r"比值")
ax2.legend(frameon=False, fontsize=9)
clean_axes(ax2)

plt.tight_layout(w_pad=1.6)
save_fig(fig, "nt_prime_counting_pnt")
plt.close(fig)
print("Saved nt_prime_counting_pnt.pdf")
'''),
        ("md", "## 实验 2：欧拉函数 $\\varphi(n)$ 分布与二次剩余勒让德符号矩阵"),
        ("code", r'''M = 120
phi = np.arange(M + 1)
for i in range(2, M + 1):
    if phi[i] == i:
        phi[i::i] -= phi[i::i] // i

primes_small = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
leg = np.zeros((len(primes_small), len(primes_small)))
for i, p in enumerate(primes_small):
    for j, q in enumerate(primes_small):
        if i != j:
            val = pow(p, (q - 1) // 2, q)
            leg[i, j] = 1 if val == 1 else -1

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.8))
ns = np.arange(1, M + 1)
ax1.scatter(ns, phi[1:], s=14, color=NAVY, alpha=0.8)
ax1.plot(ns, ns - 1, color=BURGUNDY, ls="--", lw=1.1, label=r"素数上界 $n-1$")
ax1.plot(ns, 0.5 * ns, color=TEAL, ls=":", lw=1.1, label=r"参考线 $n/2$")
ax1.set_title(r"欧拉函数 $\varphi(n)$ 散点分布 ($1 \leq n \leq 120$)", fontsize=10.5)
ax1.set_xlabel(r"$n$"); ax1.set_ylabel(r"$\varphi(n)$")
ax1.legend(frameon=False, fontsize=8.5)
clean_axes(ax1)

ax2.imshow(leg, cmap="RdBu", vmin=-1, vmax=1)
ax2.set_xticks(range(len(primes_small))); ax2.set_yticks(range(len(primes_small)))
ax2.set_xticklabels(primes_small, fontsize=8.5); ax2.set_yticklabels(primes_small, fontsize=8.5)
ax2.set_title(r"奇素数间勒让德符号 $\left(\frac{p}{q}\right)$ 与二次互反对称性", fontsize=10)
ax2.set_xlabel(r"$q$"); ax2.set_ylabel(r"$p$")

plt.tight_layout(w_pad=1.6)
save_fig(fig, "nt_euler_phi_reciprocity")
plt.close(fig)
print("Saved nt_euler_phi_reciprocity.pdf")
'''),
    ],

    # =========================================================================
    # Part 9: 密码学
    # =========================================================================
    "09_cryptography.ipynb": [
        ("md", "# 第九部分实验：密码学（Cryptography）\n\n本实验对应第九部分内容，定量可视化哈希函数的生日碰撞概率曲线，并展示二维格基约简（高斯/LLL 约简）与最短向量问题（SVP）的几何直观，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：生日悖论碰撞概率与哈希输出长度"),
        ("code", r'''fig, ax = plt.subplots(figsize=(6.8, 3.8))
log_ratio = np.linspace(-3.0, 1.5, 400)  # log10(q / 2^(n/2))
for label, c, ls in [
    (r"$n=32$（$2^{16}$ 级）", BURGUNDY, "-"),
    (r"$n=64$（$2^{32}$ 级）", OCHRE, "--"),
    (r"$n=128$（$2^{64}$ 级）", TEAL, "-."),
    (r"$n=256$（$2^{128}$ 级，SHA-256）", NAVY, ":"),
]:
    pass
# 统一以归一化查询量 u = q / sqrt(2^n) 绘制精确渐近曲线 + 关键位宽标注
u = np.logspace(-2, 0.8, 400)
p_coll = 1.0 - np.exp(-0.5 * u**2)
ax.semilogx(u, p_coll, color=NAVY, lw=2.2, label=r"$P_{\mathrm{coll}} \approx 1 - \exp(-q^2 / 2^{n+1})$")
u50 = np.sqrt(2.0 * np.log(2.0))
ax.axvline(u50, color=BURGUNDY, ls="--", lw=1.2)
ax.axhline(0.5, color=SLATE, ls=":", lw=1.0)
ax.scatter([u50], [0.5], color=BURGUNDY, s=42, zorder=5)
ax.annotate(r"$q \approx 1.1774\cdot 2^{n/2}\ (P=50\%)$",
            xy=(u50, 0.5), xytext=(0.06, 0.62),
            arrowprops=dict(arrowstyle="->", color=BURGUNDY, lw=1.0),
            fontsize=9.5, color=BURGUNDY)
ax.set_xlabel(r"归一化查询次数 $q / 2^{n/2}$")
ax.set_ylabel(r"至少发生一次碰撞的概率")
ax.set_title(r"密码学哈希函数的生日攻击碰撞概率曲线", fontsize=10.5)
ax.legend(frameon=False, fontsize=9, loc="lower right")
clean_axes(ax)
save_fig(fig, "crypto_birthday_collision")
plt.close(fig)
print(f"50% collision factor = {u50:.4f}; saved crypto_birthday_collision.pdf")
'''),
        ("md", "## 实验 2：二维格、好基/坏基与 SVP/CVP 几何"),
        ("code", r'''# 坏基 B_bad 与约简后的好基 B_good 生成完全相同的二维格
b1_good = np.array([1.0, 0.2])
b2_good = np.array([0.2, 1.1])
b1_bad = 3 * b1_good + 2 * b2_good
b2_bad = 4 * b1_good + 3 * b2_good  # det([[3,2],[4,3]]) = 1 -> 同一格!
print("det(U) =", round(np.linalg.det(np.array([[3, 2], [4, 3]]))))

pts = np.array([i * b1_good + j * b2_good for i in range(-5, 6) for j in range(-5, 6)])
target = np.array([2.42, 1.78])
dists = np.linalg.norm(pts - target, axis=1)
nearest = pts[np.argmin(dists)]

fig, ax = plt.subplots(figsize=(6.4, 4.4))
ax.scatter(pts[:, 0], pts[:, 1], color=SLATE, s=18, alpha=0.65, label=r"格点 $\mathcal{L}(\mathbf{B})$")
ax.quiver(0, 0, b1_bad[0], b1_bad[1], angles="xy", scale_units="xy", scale=1, color=BURGUNDY, width=0.006, label=r"病态长基（公钥）")
ax.quiver(0, 0, b2_bad[0], b2_bad[1], angles="xy", scale_units="xy", scale=1, color=BURGUNDY, width=0.006)
ax.quiver(0, 0, b1_good[0], b1_good[1], angles="xy", scale_units="xy", scale=1, color=TEAL, width=0.008, label=r"约简短正交基（私钥/LLL）")
ax.quiver(0, 0, b2_good[0], b2_good[1], angles="xy", scale_units="xy", scale=1, color=TEAL, width=0.008)
ax.scatter([target[0]], [target[1]], color=OCHRE, marker="x", s=65, lw=2.0, zorder=5, label=r"目标点 $\mathbf{t}$（CVP）")
ax.plot([target[0], nearest[0]], [target[1], nearest[1]], color=OCHRE, ls="--", lw=1.2)
ax.set_xlim(-2.2, 5.2); ax.set_ylim(-1.6, 4.6)
ax.set_aspect("equal")
ax.set_xlabel(r"$x_1$"); ax.set_ylabel(r"$x_2$")
ax.set_title(r"二维格中的病态基、约简短基与最近格点（CVP）", fontsize=10.5)
ax.legend(frameon=False, fontsize=8.5, loc="upper left")
clean_axes(ax)
save_fig(fig, "crypto_lattice_svp_cvp")
plt.close(fig)
print("Saved crypto_lattice_svp_cvp.pdf")
'''),
    ],

    # =========================================================================
    # Part 10: 矩阵分析
    # =========================================================================
    "10_matrix_analysis.ipynb": [
        ("md", "# 第十部分实验：矩阵分析（Matrix Analysis）\n\n本实验对应第十部分内容，通过 Python 绘制复平面盖尔圆盘定理特征值定位图，并可视化矩阵指数 $\\mathrm{e}^{\\mathbf{A}t}$ 在不同谱半径与非正规瞬态放大下的范数演化，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：盖尔圆盘（Gershgorin Disks）与真实特征值定位"),
        ("code", r'''from matplotlib.patches import Circle

A = np.array([
    [4.0 + 0.5j,  0.4 - 0.2j, -0.3 + 0.1j],
    [0.2 + 0.3j, -2.0 + 1.2j,  0.5 + 0.0j],
    [-0.1 + 0.2j, 0.3 - 0.4j,  1.2 - 1.8j],
])
eigs = np.linalg.eigvals(A)
print("Eigenvalues:", np.round(eigs, 3))

fig, ax = plt.subplots(figsize=(6.4, 4.4))
colors = [NAVY, TEAL, OCHRE]
for i in range(A.shape[0]):
    c = A[i, i]
    r = np.sum(np.abs(A[i, :])) - np.abs(c)
    ax.add_patch(Circle((c.real, c.imag), r, facecolor=colors[i], alpha=0.14,
                        edgecolor=colors[i], lw=1.4, label=rf"$D_{i+1}: |z - ({c.real:.1f}{c.imag:+.1f}\mathrm{{i}})| \leq {r:.2f}$"))
    ax.scatter([c.real], [c.imag], color=colors[i], marker="+", s=55, lw=1.5)
ax.scatter(eigs.real, eigs.imag, color=BURGUNDY, s=48, zorder=6, label=r"真实特征值 $\lambda_k$")
ax.axhline(0, color=SLATE, lw=0.7); ax.axvline(0, color=SLATE, lw=0.7)
ax.set_xlim(-3.5, 5.5); ax.set_ylim(-3.2, 2.8)
ax.set_aspect("equal")
ax.set_xlabel(r"$\operatorname{Re}(z)$"); ax.set_ylabel(r"$\operatorname{Im}(z)$")
ax.set_title(r"盖尔圆盘定理：复矩阵特征值的圆盘定位", fontsize=10.5)
ax.legend(frameon=False, fontsize=8.5, loc="lower left")
clean_axes(ax)
save_fig(fig, "ma_gershgorin_disks")
plt.close(fig)
print("Saved ma_gershgorin_disks.pdf")
'''),
        ("md", "## 实验 2：正规矩阵与非正规矩阵指数 $\\|\\mathrm{e}^{\\mathbf{A}t}\\|_2$ 的瞬态增长"),
        ("code", r'''from scipy.linalg import expm

A_norm = np.array([[-0.5, 0.0], [0.0, -1.0]])
A_nonnorm = np.array([[-0.5, 6.0], [0.0, -1.0]])  # 相同特征值但非正规
ts = np.linspace(0, 10, 300)
n_norm = [np.linalg.norm(expm(A_norm * t), 2) for t in ts]
n_non = [np.linalg.norm(expm(A_nonnorm * t), 2) for t in ts]

fig, ax = plt.subplots(figsize=(6.8, 3.8))
ax.plot(ts, n_norm, color=TEAL, lw=2.0, label=r"正规矩阵 $\mathbf{A}_1$（单调衰减）")
ax.plot(ts, n_non, color=BURGUNDY, lw=2.0, label=r"非正规矩阵 $\mathbf{A}_2$（同谱但存在瞬态放大）")
ax.plot(ts, np.exp(-0.5 * ts), color=NAVY, ls="--", lw=1.2, label=r"渐近包络 $\mathrm{e}^{\alpha(\mathbf{A}) t}$")
ax.set_xlabel(r"时间 $t$"); ax.set_ylabel(r"谱范数 $\|\mathrm{e}^{\mathbf{A}t}\|_2$")
ax.set_title(r"矩阵指数范数演化：特征值横坐标与非正规瞬态增长", fontsize=10.5)
ax.legend(frameon=False, fontsize=9)
clean_axes(ax)
save_fig(fig, "ma_matrix_exp_transient")
plt.close(fig)
print("Saved ma_matrix_exp_transient.pdf")
'''),
    ],

    # =========================================================================
    # Part 11: 矢量分析
    # =========================================================================
    "11_vector_analysis.ipynb": [
        ("md", "# 第十一部分实验：矢量分析（Vector Analysis）\n\n本实验对应第十一部分内容，通过 Python 可视化散度源场、无散旋涡场与保守势场的矢量场流线，以及三维圆柱螺旋线上的 Frenet--Serret 活动标架 $(\\mathbf{T}, \\mathbf{N}, \\mathbf{B})$，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：散度场、旋涡场与保守梯度场对比"),
        ("code", r'''xg = np.linspace(-2.0, 2.0, 18)
X, Y = np.meshgrid(xg, xg)
fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.3))

# 1. 源场 F=(x, y)
axes[0].streamplot(X, Y, X, Y, color=TEAL, linewidth=1.0, density=1.1)
axes[0].set_title(r"正散度无旋场 $\mathbf{F}=(x,y)$", fontsize=10)
# 2. 旋涡场 F=(-y, x)
axes[1].streamplot(X, Y, -Y, X, color=BURGUNDY, linewidth=1.0, density=1.1)
axes[1].set_title(r"无散有旋场 $\mathbf{F}=(-y,x)$", fontsize=10)
# 3. 鞍点势场 F=grad(x^2-y^2)/2 = (x, -y)
xf = np.linspace(-2.0, 2.0, 200)
Xf, Yf = np.meshgrid(xf, xf)
axes[2].contour(Xf, Yf, 0.5*(Xf**2 - Yf**2), levels=9, colors=SLATE, linewidths=0.7, alpha=0.7)
axes[2].streamplot(X, Y, X, -Y, color=NAVY, linewidth=1.0, density=1.1)
axes[2].set_title(r"保守势场 $\mathbf{F}=\nabla\phi$ 与等势线", fontsize=10)

for ax in axes:
    ax.set_aspect("equal")
    ax.set_xlabel(r"$x$"); ax.set_ylabel(r"$y$")
    clean_axes(ax, grid=False)

plt.tight_layout(w_pad=1.2)
save_fig(fig, "va_div_curl_fields")
plt.close(fig)
print("Saved va_div_curl_fields.pdf")
'''),
        ("md", "## 实验 2：三维螺旋线与 Frenet--Serret 活动标架"),
        ("code", r'''t = np.linspace(0, 3.5 * np.pi, 400)
R, c = 1.0, 0.35
rx, ry, rz = R * np.cos(t), R * np.sin(t), c * t
t0 = 1.6 * np.pi
p0 = np.array([R * np.cos(t0), R * np.sin(t0), c * t0])
speed = np.hypot(R, c)
T_vec = np.array([-R * np.sin(t0), R * np.cos(t0), c]) / speed
N_vec = np.array([-np.cos(t0), -np.sin(t0), 0.0])
B_vec = np.cross(T_vec, N_vec)

fig = plt.figure(figsize=(6.0, 4.4))
ax = fig.add_subplot(111, projection="3d")
ax.plot(rx, ry, rz, color=NAVY, lw=1.8, label=r"螺旋线 $\mathbf{r}(t)$")
ax.scatter([p0[0]], [p0[1]], [p0[2]], color=BURGUNDY, s=36)
for v, col, name in [(T_vec, BURGUNDY, r"$\mathbf{T}$"), (N_vec, TEAL, r"$\mathbf{N}$"), (B_vec, OCHRE, r"$\mathbf{B}$")]:
    ax.quiver(p0[0], p0[1], p0[2], v[0], v[1], v[2], length=0.85, color=col, lw=2.0)
    tip = p0 + 0.98 * v
    ax.text(tip[0], tip[1], tip[2], name, color=col, fontsize=10.5)
ax.set_xlabel(r"$x$"); ax.set_ylabel(r"$y$"); ax.set_zlabel(r"$z$")
ax.set_title(r"三维螺旋线上的 Frenet--Serret 活动标架 $(\mathbf{T},\mathbf{N},\mathbf{B})$", fontsize=10.5)
ax.view_init(elev=22, azim=35)
save_fig(fig, "va_frenet_helix")
plt.close(fig)
print("Saved va_frenet_helix.pdf")
'''),
    ],

    # =========================================================================
    # Part 12: 复变函数与积分变换
    # =========================================================================
    "12_complex_analysis_and_transforms.ipynb": [
        ("md", "# 第十二部分实验：复变函数与积分变换（Complex Analysis & Integral Transforms）\n\n本实验对应第十二部分内容，绘制复有理函数的相角域着色（Domain Coloring）与模长等值线图，以及 $s$ 平面左半平面到 $z$ 平面单位圆内部的共形稳定性映射，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：复变函数域着色（零点与极点的相位绕数）"),
        ("code", r'''from matplotlib.colors import hsv_to_rgb

x = np.linspace(-2.2, 2.2, 420)
y = np.linspace(-2.0, 2.0, 380)
X, Y = np.meshgrid(x, y)
Z = X + 1j * Y
W = (Z - 1.0) / ((Z + 1.0) * (Z - 1j))  # 零点 z=1，极点 z=-1, i

hue = (np.angle(W) / (2 * np.pi)) % 1.0
mag = np.abs(W)
sat = np.full_like(hue, 0.72)
val = 0.55 + 0.42 * (1.0 - np.abs(2.0 * ((np.log2(mag + 1e-12)) % 1.0) - 1.0))
rgb = hsv_to_rgb(np.stack([hue, sat, val], axis=-1))

fig, ax = plt.subplots(figsize=(6.2, 4.4))
ax.imshow(rgb, extent=[-2.2, 2.2, -2.0, 2.0], origin="lower")
ax.scatter([1], [0], color="white", edgecolors="black", s=55, zorder=5, label=r"一阶零点 $z=1$")
ax.scatter([-1, 0], [0, 1], color="black", marker="x", s=65, lw=2.0, zorder=5, label=r"一阶极点 $z=-1,\mathrm{i}$")
ax.set_xlabel(r"$\operatorname{Re}(z)$"); ax.set_ylabel(r"$\operatorname{Im}(z)$")
ax.set_title(r"$f(z) = \frac{z-1}{(z+1)(z-\mathrm{i})}$ 的相角域着色与等模线", fontsize=10.5)
ax.legend(frameon=True, facecolor="white", framealpha=0.88, fontsize=8.5, loc="lower right")
save_fig(fig, "ca_domain_coloring")
plt.close(fig)
print("Saved ca_domain_coloring.pdf")
'''),
        ("md", "## 实验 2：拉普拉斯 $s$ 平面与 $Z$ 变换 $z$ 平面稳定性共形映射"),
        ("code", r'''fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.9))
# s-plane: Re(s) < 0 稳定区
ax1.axvspan(-3.0, 0.0, color=TEAL, alpha=0.14, label=r"稳定区 $\operatorname{Re}(s)<0$")
ax1.axvline(0, color=NAVY, lw=1.6)
ax1.axhline(0, color=SLATE, lw=0.8)
poles_s = [-0.6 + 1.4j, -0.6 - 1.4j, -1.8 + 0j]
ax1.scatter([p.real for p in poles_s], [p.imag for p in poles_s], color=BURGUNDY, marker="x", s=65, lw=2.0, label=r"稳定系统极点")
ax1.set_xlim(-2.8, 1.4); ax1.set_ylim(-2.4, 2.4)
ax1.set_title(r"连续系统 $s$ 平面（$z = \mathrm{e}^{s T}$ 映射前）", fontsize=10.5)
ax1.set_xlabel(r"$\sigma = \operatorname{Re}(s)$"); ax1.set_ylabel(r"$\omega = \operatorname{Im}(s)$")
ax1.legend(frameon=False, fontsize=8.5, loc="upper right")
clean_axes(ax1)

# z-plane: |z| < 1 稳定区
th = np.linspace(0, 2*np.pi, 300)
ax2.fill(np.cos(th), np.sin(th), color=TEAL, alpha=0.14, label=r"稳定区 $|z|<1$")
ax2.plot(np.cos(th), np.sin(th), color=NAVY, lw=1.6)
ax2.axhline(0, color=SLATE, lw=0.8); ax2.axvline(0, color=SLATE, lw=0.8)
T = 0.5
poles_z = [np.exp(p * T) for p in poles_s]
ax2.scatter([p.real for p in poles_z], [p.imag for p in poles_z], color=BURGUNDY, marker="x", s=65, lw=2.0, label=r"映射后极点 $z_k=\mathrm{e}^{s_k T}$")
ax2.set_xlim(-1.45, 1.45); ax2.set_ylim(-1.45, 1.45)
ax2.set_aspect("equal")
ax2.set_title(r"离散系统 $z$ 平面（单位圆内部稳定）", fontsize=10.5)
ax2.set_xlabel(r"$\operatorname{Re}(z)$"); ax2.set_ylabel(r"$\operatorname{Im}(z)$")
ax2.legend(frameon=False, fontsize=8.5, loc="upper right")
clean_axes(ax2)

plt.tight_layout(w_pad=1.6)
save_fig(fig, "ca_laplace_z_roc")
plt.close(fig)
print("Saved ca_laplace_z_roc.pdf")
'''),
    ],

    # =========================================================================
    # Part 13: 测度论
    # =========================================================================
    "13_measure_theory.ipynb": [
        ("md", "# 第十三部分实验：测度论（Measure Theory）\n\n本实验对应第十三部分内容，通过 Python 对比黎曼积分（定义域竖直分割）与勒贝格积分（值域水平分层简单函数逼近），并绘制康托尔函数（魔鬼阶梯）以直观展示奇异连续测度，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：黎曼竖直分割 vs 勒贝格值域水平分层"),
        ("code", r'''x = np.linspace(0, 1, 500)
f = 0.25 + 0.65 * np.sin(np.pi * x) + 0.18 * np.sin(3 * np.pi * x)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.8))
# 黎曼分割
ax1.plot(x, f, color=NAVY, lw=2.0)
xr = np.linspace(0, 1, 9)
for i in range(len(xr) - 1):
    xm = 0.5 * (xr[i] + xr[i+1])
    ym = 0.25 + 0.65 * np.sin(np.pi * xm) + 0.18 * np.sin(3 * np.pi * xm)
    ax1.bar(xr[i], ym, width=xr[i+1]-xr[i], align="edge", color=TEAL, alpha=0.25, edgecolor=TEAL, lw=1.0)
ax1.set_title(r"黎曼积分：对定义域 $x$ 做竖直区间划分", fontsize=10.5)
ax1.set_xlabel(r"$x$"); ax1.set_ylabel(r"$f(x)$")
clean_axes(ax1)

# 勒贝格水平分层
ax2.plot(x, f, color=NAVY, lw=2.0)
levels = np.linspace(0.25, 1.0, 7)
for k in range(len(levels) - 1):
    yk = levels[k]
    ax2.axhline(yk, color=BURGUNDY, ls=":", lw=0.9, alpha=0.8)
    mask = f >= yk
    ax2.fill_between(x, yk, np.minimum(f, levels[k+1]), where=mask, color=BURGUNDY, alpha=0.18)
ax2.set_title(r"勒贝格积分：对值域 $y$ 做水平分层 $\mu(\{f \geq y_k\})$", fontsize=10.5)
ax2.set_xlabel(r"$x$"); ax2.set_ylabel(r"$f(x)$")
clean_axes(ax2)

plt.tight_layout(w_pad=1.6)
save_fig(fig, "mt_riemann_vs_lebesgue")
plt.close(fig)
print("Saved mt_riemann_vs_lebesgue.pdf")
'''),
        ("md", "## 实验 2：康托尔函数（魔鬼阶梯）与奇异连续分布"),
        ("code", r'''def cantor_stairs(depth=7):
    xs = np.array([0.0, 1.0])
    ys = np.array([0.0, 1.0])
    for _ in range(depth):
        xs = np.concatenate([xs / 3.0, (xs + 2.0) / 3.0])
        ys = np.concatenate([ys / 2.0, (ys + 1.0) / 2.0])
    return xs, ys

fig, ax = plt.subplots(figsize=(6.6, 3.9))
for d, col, ls, lbl in [(2, SLATE, ":", r"迭代 $n=2$"), (4, TEAL, "--", r"迭代 $n=4$"), (8, NAVY, "-", r"极限康托尔函数 $c(x)$")]:
    xc, yc = cantor_stairs(d)
    ax.plot(xc, yc, color=col, ls=ls, lw=1.9 if d == 8 else 1.1, label=lbl)
ax.set_xlabel(r"$x \in [0, 1]$"); ax.set_ylabel(r"$c(x)$")
ax.set_title(r"康托尔函数（魔鬼阶梯）：连续、$c'(x)=0$ a.e. 但 $c(1)-c(0)=1$", fontsize=10)
ax.legend(frameon=False, fontsize=9, loc="upper left")
clean_axes(ax)
save_fig(fig, "mt_cantor_devil_staircase")
plt.close(fig)
print("Saved mt_cantor_devil_staircase.pdf")
'''),
    ],
}

NOTEBOOKS.update({
    # =========================================================================
    # Part 14: 常微分方程与偏微分方程
    # =========================================================================
    "14_ode_and_pde.ipynb": [
        ("md", "# 第十四部分实验：常微分方程与偏微分方程（ODE & PDE）\n\n本实验对应第十四部分内容，通过 Python 绘制 Van der Pol 极限环相平面与一维无粘 Burgers 方程激波形成过程，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：Van der Pol 振子相平面与稳定极限环"),
        ("code", r'''from scipy.integrate import solve_ivp

mu = 1.5
def vdp(t, y):
    return [y[1], mu * (1.0 - y[0]**2) * y[1] - y[0]]

fig, ax = plt.subplots(figsize=(6.4, 4.2))
xg = np.linspace(-3.0, 3.0, 20)
yg = np.linspace(-3.5, 3.5, 20)
X, Y = np.meshgrid(xg, yg)
U, V = Y, mu * (1.0 - X**2) * Y - X
M = np.hypot(U, V) + 1e-9
ax.quiver(X, Y, U / M, V / M, color=SLATE, alpha=0.45, scale=26)

for y0, col, lbl in [([0.2, 0.0], TEAL, r"内部轨线 $(0.2,0)$"),
                     ([2.8, 2.2], OCHRE, r"外部轨线 $(2.8,2.2)$")]:
    sol = solve_ivp(vdp, [0, 24], y0, max_step=0.05)
    ax.plot(sol.y[0], sol.y[1], color=col, lw=1.4, label=lbl)
sol_lc = solve_ivp(vdp, [0, 30], [2.0, 0.0], t_eval=np.linspace(15, 30, 600))
ax.plot(sol_lc.y[0], sol_lc.y[1], color=BURGUNDY, lw=2.2, label=r"稳定极限环 ($\mu=1.5$)")
ax.scatter([0], [0], color=NAVY, s=40, zorder=5, label=r"不稳定原点")
ax.set_xlim(-3.0, 3.0); ax.set_ylim(-3.5, 3.5)
ax.set_xlabel(r"$x$"); ax.set_ylabel(r"$\dot{x}$")
ax.set_title(r"Van der Pol 方程相平面与吸引极限环", fontsize=10.5)
ax.legend(frameon=False, fontsize=8.5, loc="upper right")
clean_axes(ax)
save_fig(fig, "de_vdp_limit_cycle")
plt.close(fig)
print("Saved de_vdp_limit_cycle.pdf")
'''),
        ("md", "## 实验 2：一维无粘 Burgers 方程特征线相交与激波陡化"),
        ("code", r'''# u_t + u u_x = 0, 初值 u0(x) = exp(-x^2), Lax-Friedrichs 守恒格式
nx = 400
x = np.linspace(-2.5, 4.0, nx)
dx = x[1] - x[0]
u = np.exp(-x**2)
dt = 0.4 * dx
snapshots = {0.0: u.copy()}
t = 0.0
for step in range(1, 220):
    f = 0.5 * u**2
    u_new = u.copy()
    u_new[1:-1] = 0.5 * (u[2:] + u[:-2]) - (dt / (2 * dx)) * (f[2:] - f[:-2])
    u = u_new
    t += dt
    for target in (0.6, 1.2, 2.0):
        if target not in snapshots and t >= target:
            snapshots[target] = u.copy()

fig, ax = plt.subplots(figsize=(6.8, 3.8))
for (ts_val, u_snap), col, ls in zip(snapshots.items(), [NAVY, TEAL, OCHRE, BURGUNDY], ["-", "--", "-.", "-"]):
    ax.plot(x, u_snap, color=col, ls=ls, lw=1.8, label=rf"$t = {ts_val:.1f}$")
ax.set_xlabel(r"空间坐标 $x$"); ax.set_ylabel(r"$u(t, x)$")
ax.set_title(r"一维无粘 Burgers 方程 $u_t + u u_x = 0$ 波前陡化与激波形成", fontsize=10.5)
ax.legend(frameon=False, fontsize=9)
clean_axes(ax)
save_fig(fig, "de_burgers_shock")
plt.close(fig)
print("Saved de_burgers_shock.pdf")
'''),
    ],

    # =========================================================================
    # Part 15: 数值分析
    # =========================================================================
    "15_numerical_analysis.ipynb": [
        ("md", "# 第十五部分实验：数值分析（Numerical Analysis）\n\n本实验对应第十五部分内容，通过 Python 对比龙格函数在等距节点与切比雪夫节点下的多项式插值误差，并验证显式欧拉、RK4 与梯形法在刚性方程上的收敛阶与数值稳定性，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：龙格现象——等距节点 vs 切比雪夫节点插值"),
        ("code", r'''from scipy.interpolate import BarycentricInterpolator

f_runge = lambda x: 1.0 / (1.0 + 25.0 * x**2)
xx = np.linspace(-1, 1, 500)
yy = f_runge(xx)

n = 12
x_eq = np.linspace(-1, 1, n + 1)
x_ch = np.cos((2 * np.arange(n + 1) + 1) * np.pi / (2 * (n + 1)))
p_eq = BarycentricInterpolator(x_eq, f_runge(x_eq))(xx)
p_ch = BarycentricInterpolator(x_ch, f_runge(x_ch))(xx)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.8))
ax1.plot(xx, yy, color=NAVY, lw=2.0, label=r"龙格函数 $1/(1+25x^2)$")
ax1.plot(xx, p_eq, color=BURGUNDY, ls="--", lw=1.5, label=rf"等距节点 ($n={n}$)")
ax1.plot(xx, p_ch, color=TEAL, ls="-.", lw=1.6, label=rf"切比雪夫节点 ($n={n}$)")
ax1.set_ylim(-0.6, 1.5)
ax1.set_xlabel(r"$x$"); ax1.set_ylabel(r"$y$")
ax1.set_title(r"龙格现象：边界剧烈振荡与切比雪夫抑制", fontsize=10.5)
ax1.legend(frameon=False, fontsize=8.5)
clean_axes(ax1)

ns = np.arange(4, 30, 2)
err_eq, err_ch = [], []
for k in ns:
    xe = np.linspace(-1, 1, k + 1)
    xc = np.cos((2 * np.arange(k + 1) + 1) * np.pi / (2 * (k + 1)))
    err_eq.append(np.max(np.abs(BarycentricInterpolator(xe, f_runge(xe))(xx) - yy)))
    err_ch.append(np.max(np.abs(BarycentricInterpolator(xc, f_runge(xc))(xx) - yy)))
ax2.semilogy(ns, err_eq, "o-", color=BURGUNDY, lw=1.6, ms=4, label=r"等距节点最大误差")
ax2.semilogy(ns, err_ch, "s-", color=TEAL, lw=1.6, ms=4, label=r"切比雪夫节点最大误差")
ax2.set_xlabel(r"插值多项式次数 $n$"); ax2.set_ylabel(r"$\|f - P_n\|_\infty$")
ax2.set_title(r"一致逼近误差随次数 $n$ 的指数发散与收敛", fontsize=10.5)
ax2.legend(frameon=False, fontsize=8.5)
clean_axes(ax2)

plt.tight_layout(w_pad=1.6)
save_fig(fig, "na_runge_chebyshev")
plt.close(fig)
print("Saved na_runge_chebyshev.pdf")
'''),
        ("md", "## 实验 2：ODE 数值格式收敛阶（log-log）与绝对稳定域对比"),
        ("code", r'''# y' = -2y, y(0) = 1, T = 1
hs = np.array([0.2, 0.1, 0.05, 0.025, 0.0125])
err_eu, err_rk2, err_rk4 = [], [], []
exact = np.exp(-2.0)
for h in hs:
    nsteps = int(round(1.0 / h))
    ye = yr2 = yr4 = 1.0
    for _ in range(nsteps):
        ye = ye * (1 - 2 * h)
        yr2 = yr2 * (1 - 2 * h + 2 * h**2)
        yr4 = yr4 * (1 - 2 * h + 2 * h**2 - (4/3) * h**3 + (2/3) * h**4)
    err_eu.append(abs(ye - exact))
    err_rk2.append(abs(yr2 - exact))
    err_rk4.append(abs(yr4 - exact))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.8))
ax1.loglog(hs, err_eu, "o-", color=BURGUNDY, lw=1.6, label=r"显式 Euler ($O(h)$)")
ax1.loglog(hs, err_rk2, "s-", color=OCHRE, lw=1.6, label=r"经典 RK2 ($O(h^2)$)")
ax1.loglog(hs, err_rk4, "^-", color=TEAL, lw=1.6, label=r"经典 RK4 ($O(h^4)$)")
ax1.set_xlabel(r"步长 $h$"); ax1.set_ylabel(r"$t=1$ 处全局误差")
ax1.set_title(r"全局截断误差的双对数收敛阶验证", fontsize=10.5)
ax1.legend(frameon=False, fontsize=8.5)
clean_axes(ax1)

# 绝对稳定域 |R(z)| <= 1
xg = np.linspace(-3.4, 1.2, 320)
yg = np.linspace(-3.2, 3.2, 320)
X, Y = np.meshgrid(xg, yg)
Z = X + 1j * Y
R1 = np.abs(1 + Z)
R2 = np.abs(1 + Z + 0.5 * Z**2)
R4 = np.abs(1 + Z + 0.5 * Z**2 + Z**3 / 6 + Z**4 / 24)
ax2.contourf(X, Y, R4, levels=[0, 1], colors=[TEAL], alpha=0.18)
ax2.contour(X, Y, R4, levels=[1], colors=[TEAL], linewidths=1.8)
ax2.contour(X, Y, R2, levels=[1], colors=[OCHRE], linewidths=1.5, linestyles="--")
ax2.contour(X, Y, R1, levels=[1], colors=[BURGUNDY], linewidths=1.5, linestyles=":")
ax2.axhline(0, color=SLATE, lw=0.7); ax2.axvline(0, color=SLATE, lw=0.7)
ax2.plot([], [], color=BURGUNDY, ls=":", lw=1.6, label="Euler")
ax2.plot([], [], color=OCHRE, ls="--", lw=1.6, label="RK2")
ax2.plot([], [], color=TEAL, lw=1.8, label="RK4")
ax2.set_aspect("equal")
ax2.set_xlabel(r"$\operatorname{Re}(z)$"); ax2.set_ylabel(r"$\operatorname{Im}(z)$")
ax2.set_title(r"显式龙格--库塔法绝对稳定域 $|R(z)| \leq 1$", fontsize=10.5)
ax2.legend(frameon=False, fontsize=8.5, loc="upper right")
clean_axes(ax2)

plt.tight_layout(w_pad=1.6)
save_fig(fig, "na_rk_convergence_stability")
plt.close(fig)
print("Saved na_rk_convergence_stability.pdf")
'''),
    ],

    # =========================================================================
    # Part 16: 优化理论
    # =========================================================================
    "16_optimization_theory.ipynb": [
        ("md", "# 第十六部分实验：优化理论（Optimization Theory）\n\n本实验对应第十六部分内容，在病态二次型等高线上对比梯度下降、重球动量、Adam 与牛顿法的迭代轨迹，并可视化高斯过程贝叶斯优化的代理模型与采集函数权衡，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：病态二次型上 GD、动量、Adam 与牛顿法优化轨迹"),
        ("code", r'''# f(x, y) = 0.5 * (x^2 + 12 * y^2)
H = np.diag([1.0, 12.0])
grad = lambda x: H @ x
x0 = np.array([3.6, 1.2])

def run_gd(lr=0.145, steps=35):
    xs = [x0.copy()]
    for _ in range(steps):
        xs.append(xs[-1] - lr * grad(xs[-1]))
    return np.array(xs)

def run_mom(lr=0.08, beta=0.72, steps=35):
    xs = [x0.copy()]; v = np.zeros(2)
    for _ in range(steps):
        v = beta * v + grad(xs[-1])
        xs.append(xs[-1] - lr * v)
    return np.array(xs)

def run_adam(lr=0.35, b1=0.85, b2=0.99, steps=35):
    xs = [x0.copy()]; m = np.zeros(2); v = np.zeros(2)
    for t in range(1, steps + 1):
        g = grad(xs[-1])
        m = b1 * m + (1 - b1) * g
        v = b2 * v + (1 - b2) * g**2
        mh, vh = m / (1 - b1**t), v / (1 - b2**t)
        xs.append(xs[-1] - lr * mh / (np.sqrt(vh) + 1e-8))
    return np.array(xs)

p_gd, p_mom, p_adam = run_gd(), run_mom(), run_adam()
p_newt = np.array([x0, np.zeros(2)])

fig, ax = plt.subplots(figsize=(7.0, 4.1))
xg = np.linspace(-0.5, 4.0, 300); yg = np.linspace(-1.6, 1.6, 300)
X, Y = np.meshgrid(xg, yg)
ax.contour(X, Y, 0.5 * (X**2 + 12 * Y**2), levels=[0.3, 1.0, 2.5, 5.0, 9.0, 15.0], colors=SLATE, linewidths=0.75, alpha=0.6)
ax.plot(p_gd[:, 0], p_gd[:, 1], "o-", color=BURGUNDY, lw=1.3, ms=3.2, label="梯度下降（锯齿振荡）")
ax.plot(p_mom[:, 0], p_mom[:, 1], "s-", color=TEAL, lw=1.5, ms=3.2, label="重球动量法")
ax.plot(p_adam[:, 0], p_adam[:, 1], "^-", color=OCHRE, lw=1.4, ms=3.2, label="Adam 自适应优化")
ax.plot(p_newt[:, 0], p_newt[:, 1], "D-", color=NAVY, lw=2.0, ms=5.0, label="牛顿法（一步直达）")
ax.set_xlabel(r"$x_1$"); ax.set_ylabel(r"$x_2$")
ax.set_title(r"病态二次目标 $f(\mathbf{x})=\frac{1}{2}(x_1^2+12x_2^2)$ 上四类优化算法轨迹对比", fontsize=10.5)
ax.legend(frameon=False, fontsize=8.5, loc="lower right")
clean_axes(ax)
save_fig(fig, "opt_algorithms_trajectories")
plt.close(fig)
print("Saved opt_algorithms_trajectories.pdf")
'''),
        ("md", "## 实验 2：贝叶斯优化的高斯过程代理模型与 LCB 采集函数"),
        ("code", r'''f_true = lambda x: np.sin(3.0 * x) + 0.35 * x**2 - 0.6 * x
X_obs = np.array([-1.6, -0.7, 0.35, 1.55])
y_obs = f_true(X_obs)
X_grid = np.linspace(-2.0, 2.2, 300)

def rbf(a, b, ell=0.65):
    return np.exp(-0.5 * ((a[:, None] - b[None, :]) / ell)**2)

K = rbf(X_obs, X_obs) + 1e-6 * np.eye(len(X_obs))
Ks = rbf(X_grid, X_obs)
Kss = rbf(X_grid, X_grid)
alpha = np.linalg.solve(K, y_obs)
mu = Ks @ alpha
v = np.linalg.solve(K, Ks.T)
std = np.sqrt(np.maximum(0.0, np.diag(Kss) - np.sum(Ks.T * v, axis=0)))
lcb = mu - 1.96 * std
x_next = X_grid[np.argmin(lcb)]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.8, 4.8), sharex=True, gridspec_kw={"height_ratios": [2.2, 1.1]})
ax1.plot(X_grid, f_true(X_grid), color=SLATE, ls="--", lw=1.2, label=r"真实黑盒目标 $f(x)$")
ax1.plot(X_grid, mu, color=NAVY, lw=1.9, label=r"高斯过程预测均值 $\mu(x)$")
ax1.fill_between(X_grid, mu - 1.96 * std, mu + 1.96 * std, color=NAVY, alpha=0.14, label=r"95\% 置信带")
ax1.scatter(X_obs, y_obs, color=BURGUNDY, s=45, zorder=5, label=r"已评估观测点")
ax1.axvline(x_next, color=TEAL, ls=":", lw=1.5)
ax1.set_ylabel(r"$f(x)$")
ax1.set_title(r"贝叶斯优化：高斯过程后验预测与下置信界（LCB）采样决策", fontsize=10.5)
ax1.legend(frameon=False, fontsize=8.5, loc="upper left", ncol=2)
clean_axes(ax1)

ax2.plot(X_grid, -lcb, color=TEAL, lw=1.8, label=r"采集效用 $-\operatorname{LCB}(x)$")
ax2.axvline(x_next, color=TEAL, ls=":", lw=1.5)
ax2.scatter([x_next], [-lcb[np.argmin(lcb)]], color=TEAL, s=48, zorder=5, label=rf"下一采样点 $x_{{\mathrm{{next}}}}={x_next:.2f}$")
ax2.set_xlabel(r"$x$"); ax2.set_ylabel(r"采集效用")
ax2.legend(frameon=False, fontsize=8.5, loc="lower right")
clean_axes(ax2)

plt.tight_layout(h_pad=0.6)
save_fig(fig, "opt_bayesian_gp_lcb")
plt.close(fig)
print("Saved opt_bayesian_gp_lcb.pdf")
'''),
    ],

    # =========================================================================
    # Part 17: 信息论
    # =========================================================================
    "17_information_theory.ipynb": [
        ("md", "# 第十七部分实验：信息论（Information Theory）\n\n本实验对应第十七部分内容，绘制二元香农熵 $H_2(p)$ 与 BSC/BEC 信道容量曲线，以及并行高斯信道的注水功率分配（Water-filling）与高斯信源率失真函数 $R(D)$，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：二元熵函数 $H_2(p)$ 与 BSC/BEC 信道容量"),
        ("code", r'''p = np.linspace(1e-6, 1 - 1e-6, 400)
h2 = -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
c_bsc = 1.0 - h2
c_bec = 1.0 - p

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.6, 3.8))
ax1.plot(p, h2, color=NAVY, lw=2.1, label=r"$H_2(p)$")
ax1.scatter([0.5], [1.0], color=BURGUNDY, s=42, zorder=5)
ax1.annotate(r"最大熵 $H_2(0.5)=1\ \mathrm{bit}$", xy=(0.5, 1.0), xytext=(0.56, 0.85),
             arrowprops=dict(arrowstyle="->", color=BURGUNDY, lw=1.0), fontsize=9, color=BURGUNDY)
ax1.set_xlabel(r"概率 $p$"); ax1.set_ylabel(r"熵（bit）")
ax1.set_title(r"二元香农熵函数的严格凹性", fontsize=10.5)
clean_axes(ax1)

ax2.plot(p, c_bsc, color=BURGUNDY, lw=2.0, label=r"BSC 容量 $1 - H_2(p)$")
ax2.plot(p, c_bec, color=TEAL, ls="--", lw=2.0, label=r"BEC 容量 $1 - \epsilon$")
ax2.set_xlabel(r"错误率 $p$ 或擦除率 $\epsilon$"); ax2.set_ylabel(r"信道容量 $C$（bit/符号）")
ax2.set_title(r"二进制对称信道（BSC）与擦除信道（BEC）容量对比", fontsize=10.5)
ax2.legend(frameon=False, fontsize=9)
clean_axes(ax2)

plt.tight_layout(w_pad=1.6)
save_fig(fig, "it_entropy_bsc_bec")
plt.close(fig)
print("Saved it_entropy_bsc_bec.pdf")
'''),
        ("md", "## 实验 2：并行高斯信道注水算法与高斯信源率失真曲线"),
        ("code", r'''noise = np.array([0.4, 0.9, 1.6, 2.5, 3.4])
P_tot = 4.5
# 二分求解水位 nu 使得 sum max(0, nu - N_i) = P_tot
lo, hi = 0.0, 10.0
for _ in range(60):
    mid = 0.5 * (lo + hi)
    if np.sum(np.maximum(0.0, mid - noise)) < P_tot:
        lo = mid
    else:
        hi = mid
nu = 0.5 * (lo + hi)
alloc = np.maximum(0.0, nu - noise)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.8))
idx = np.arange(1, len(noise) + 1)
ax1.bar(idx, noise, color=SLATE, alpha=0.55, edgecolor=NAVY, label=r"噪声基底 $N_i$")
ax1.bar(idx, alloc, bottom=noise, color=TEAL, alpha=0.65, edgecolor=TEAL, label=r"分配功率 $P_i^*$")
ax1.axhline(nu, color=BURGUNDY, ls="--", lw=1.6, label=rf"注水水位 $\nu={nu:.2f}$")
ax1.set_xticks(idx); ax1.set_xticklabels([rf"信道 {k}" for k in idx], fontsize=8.5)
ax1.set_ylabel(r"功率 / 噪声方差")
ax1.set_title(r"并行高斯信道最优注水功率分配", fontsize=10.5)
ax1.legend(frameon=False, fontsize=8.5, loc="upper left")
clean_axes(ax1)

sigma2 = 4.0
D = np.linspace(0.08, 4.8, 300)
R = np.maximum(0.0, 0.5 * np.log2(sigma2 / D))
ax2.plot(D, R, color=NAVY, lw=2.1, label=r"$R(D)=\max\left(0,\frac{1}{2}\log_2(\sigma^2/D)\right)$")
ax2.axvline(sigma2, color=BURGUNDY, ls="--", lw=1.2)
ax2.annotate(r"$D \geq \sigma^2 \Rightarrow R(D)=0$", xy=(sigma2, 0.05), xytext=(2.2, 0.8),
             arrowprops=dict(arrowstyle="->", color=BURGUNDY, lw=1.0), fontsize=9, color=BURGUNDY)
ax2.set_xlabel(r"均方失真上限 $D$"); ax2.set_ylabel(r"率失真函数 $R(D)$（bit）")
ax2.set_title(r"高斯信源 $\mathcal{N}(0,\sigma^2)$ 率失真极限 ($\sigma^2=4$)", fontsize=10.5)
ax2.legend(frameon=False, fontsize=8.5)
clean_axes(ax2)

plt.tight_layout(w_pad=1.6)
save_fig(fig, "it_waterfilling_rd")
plt.close(fig)
print("Saved it_waterfilling_rd.pdf")
'''),
    ],

    # =========================================================================
    # Part 18: 时间序列分析
    # =========================================================================
    "18_time_series.ipynb": [
        ("md", "# 第十八部分实验：时间序列分析（Time Series Analysis）\n\n本实验对应第十八部分内容，通过 Python 模拟平稳 $\\mathrm{AR}(1)$ 与 $\\mathrm{MA}(1)$ 序列并对比样本与理论 ACF/PACF 的拖尾与截尾特征，同时演示 $\\mathrm{GARCH}(1,1)$ 波动率聚集效应与一维卡尔曼滤波跟踪，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：AR(1) 与 MA(1) 的样本 ACF 对比（拖尾 vs 截尾）"),
        ("code", r'''rng = np.random.default_rng(42)
T = 400
eps = rng.normal(0, 1, T + 50)
# AR(1): phi = 0.75
ar = np.zeros(T + 50)
for t in range(1, T + 50):
    ar[t] = 0.75 * ar[t - 1] + eps[t]
ar = ar[50:]
# MA(1): theta = 0.75
ma = eps[50:] + 0.75 * eps[49:-1]

def sample_acf(x, max_lag=15):
    xc = x - np.mean(x)
    c0 = np.dot(xc, xc)
    return np.array([np.dot(xc[:len(x)-k], xc[k:]) / c0 for k in range(max_lag + 1)])

lags = np.arange(16)
acf_ar, acf_ma = sample_acf(ar), sample_acf(ma)
ci = 1.96 / np.sqrt(T)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.8))
ax1.stem(lags, acf_ar, linefmt=NAVY, markerfmt="o", basefmt=" ")
ax1.plot(lags, 0.75**lags, color=BURGUNDY, ls="--", lw=1.4, label=r"理论 $\rho(h)=0.75^h$")
ax1.axhspan(-ci, ci, color=SLATE, alpha=0.16, label=r"95\% 置信带")
ax1.set_title(r"$\mathrm{AR}(1)\ (\phi=0.75)$：ACF 指数拖尾", fontsize=10.5)
ax1.set_xlabel(r"滞后阶 $h$"); ax1.set_ylabel(r"$\hat{\rho}(h)$")
ax1.legend(frameon=False, fontsize=8.5)
clean_axes(ax1)

ax2.stem(lags, acf_ma, linefmt=TEAL, markerfmt="o", basefmt=" ")
theo_ma = np.zeros_like(lags, dtype=float); theo_ma[0] = 1.0; theo_ma[1] = 0.75 / (1 + 0.75**2)
ax2.scatter(lags, theo_ma, color=BURGUNDY, s=26, zorder=5, label=r"理论 $\rho(h)$（$h>1$ 截尾）")
ax2.axhspan(-ci, ci, color=SLATE, alpha=0.16, label=r"95\% 置信带")
ax2.set_title(r"$\mathrm{MA}(1)\ (\theta=0.75)$：ACF 在 1 阶后截尾", fontsize=10.5)
ax2.set_xlabel(r"滞后阶 $h$"); ax2.set_ylabel(r"$\hat{\rho}(h)$")
ax2.legend(frameon=False, fontsize=8.5)
clean_axes(ax2)

plt.tight_layout(w_pad=1.6)
save_fig(fig, "ts_ar_ma_acf")
plt.close(fig)
print("Saved ts_ar_ma_acf.pdf")
'''),
        ("md", "## 实验 2：GARCH(1,1) 波动率聚集与一维卡尔曼滤波"),
        ("code", r'''rng = np.random.default_rng(7)
N = 300
z = rng.normal(0, 1, N)
h = np.zeros(N); r = np.zeros(N)
omega, alpha, beta = 0.02, 0.14, 0.82
h[0] = omega / (1 - alpha - beta)
for t in range(1, N):
    h[t] = omega + alpha * r[t - 1]**2 + beta * h[t - 1]
    r[t] = np.sqrt(h[t]) * z[t]

# 局部水平卡尔曼滤波: x_t = x_{t-1} + w_t, y_t = x_t + v_t
x_true = np.cumsum(rng.normal(0, 0.25, 120))
y_obs = x_true + rng.normal(0, 1.0, 120)
x_hat = np.zeros(120); P = 1.0; Q, R = 0.25**2, 1.0**2
for t in range(120):
    x_pred = x_hat[t - 1] if t > 0 else 0.0
    P_pred = P + Q
    K = P_pred / (P_pred + R)
    x_hat[t] = x_pred + K * (y_obs[t] - x_pred)
    P = (1 - K) * P_pred

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.8))
ax1.plot(r, color=SLATE, lw=0.8, alpha=0.8, label=r"收益率 $r_t$")
ax1.plot(2 * np.sqrt(h), color=BURGUNDY, lw=1.4, label=r"$\pm 2\sigma_t$ 条件波动带")
ax1.plot(-2 * np.sqrt(h), color=BURGUNDY, lw=1.4)
ax1.set_title(r"$\mathrm{GARCH}(1,1)$ 波动率聚集效应", fontsize=10.5)
ax1.set_xlabel(r"时间 $t$"); ax1.set_ylabel(r"$r_t$")
ax1.legend(frameon=False, fontsize=8.5)
clean_axes(ax1)

ax2.scatter(np.arange(120), y_obs, color=SLATE, s=12, alpha=0.5, label=r"含噪观测 $y_t$")
ax2.plot(x_true, color=NAVY, lw=1.6, label=r"真实隐状态 $x_t$")
ax2.plot(x_hat, color=TEAL, ls="--", lw=1.8, label=r"卡尔曼滤波估计 $\hat{x}_{t|t}$")
ax2.set_title(r"局部水平状态空间模型与卡尔曼滤波跟踪", fontsize=10.5)
ax2.set_xlabel(r"时间 $t$"); ax2.set_ylabel(r"状态值")
ax2.legend(frameon=False, fontsize=8.5)
clean_axes(ax2)

plt.tight_layout(w_pad=1.6)
save_fig(fig, "ts_garch_kalman")
plt.close(fig)
print("Saved ts_garch_kalman.pdf")
'''),
    ],

    # =========================================================================
    # Part 19: 博弈论
    # =========================================================================
    "19_game_theory.ipynb": [
        ("md", "# 第十九部分实验：博弈论（Game Theory）\n\n本实验对应第十九部分内容，绘制双人非对称博弈（性别之战）的混合策略最佳反应对应曲线与纳什均衡交点，以及石头--剪刀--布演化博弈在单纯形上的复制者动力学相轨线，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：性别之战混合策略最佳反应对应与三个纳什均衡"),
        ("code", r'''# 性别之战: 玩家 1 选 A 概率 p，玩家 2 选 A 概率 q
# 收益: (A,A)=(2,1), (B,B)=(1,2), 其余 (0,0) -> BR1 跃变点 q=1/3, BR2 跃变点 p=2/3
fig, ax = plt.subplots(figsize=(6.2, 4.2))
# BR1(q): q<1/3 -> p=0; q=1/3 -> p in [0,1]; q>1/3 -> p=1
ax.plot([0, 0, 1, 1], [0, 1/3, 1/3, 1], color=NAVY, lw=2.3, label=r"玩家 1 最佳反应 $p^*(q)$")
# BR2(p): p<2/3 -> q=0; p=2/3 -> q in [0,1]; p>2/3 -> q=1
ax.plot([0, 2/3, 2/3, 1], [0, 0, 1, 1], color=BURGUNDY, ls="--", lw=2.3, label=r"玩家 2 最佳反应 $q^*(p)$")
eqs = [(0, 0, r"纯策略均衡 $(0,0)$", (8, 8)),
       (2/3, 1/3, r"混合均衡 $(\frac{2}{3}, \frac{1}{3})$", (8, -14)),
       (1, 1, r"纯策略均衡 $(1,1)$", (-85, -14))]
for ex, ey, lbl, ofs in eqs:
    ax.scatter([ex], [ey], color=TEAL, s=65, edgecolors="#0f172a", zorder=6)
    ax.annotate(lbl, (ex, ey), xytext=ofs, textcoords="offset points", fontsize=9, color=TEAL)
ax.set_xlim(-0.06, 1.06); ax.set_ylim(-0.06, 1.06)
ax.set_xlabel(r"玩家 1 选择策略 $A$ 的概率 $p$")
ax.set_ylabel(r"玩家 2 选择策略 $A$ 的概率 $q$")
ax.set_title(r"性别之战的最佳反应对应与全部三个纳什均衡", fontsize=10.5)
ax.legend(frameon=False, fontsize=9, loc="upper left")
clean_axes(ax)
save_fig(fig, "gt_mixed_best_response")
plt.close(fig)
print("Saved gt_mixed_best_response.pdf")
'''),
        ("md", "## 实验 2：演化博弈复制者动力学（石头--剪刀--布单纯形相轨线）"),
        ("code", r'''from scipy.integrate import solve_ivp

# 标准零和 RPS: A = [[0, -1, 1], [1, 0, -1], [-1, 1, 0]] (中性周期轨道)
# 与略带耗散的 RPS (向内部均衡螺旋收敛)
def to_tri(x):
    # 顶点 (0,0), (1,0), (0.5, sqrt(3)/2)
    return x[1] + 0.5 * x[2], (np.sqrt(3) / 2.0) * x[2]

def solve_rep(A, x0, T=35):
    def rhs(t, x):
        f = A @ x
        return x * (f - x @ f)
    sol = solve_ivp(rhs, [0, T], x0, max_step=0.05)
    return sol.y

A_zero = np.array([[0, -1, 1], [1, 0, -1], [-1, 1, 0]], dtype=float)
A_attr = np.array([[0, -0.8, 1.2], [1.2, 0, -0.8], [-0.8, 1.2, 0]], dtype=float)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.4, 4.0))
tri_x = [0, 1, 0.5, 0]; tri_y = [0, 0, np.sqrt(3)/2, 0]
for ax, A_mat, title in [(ax1, A_zero, r"零和 RPS：守恒闭轨道"), (ax2, A_attr, r"正和微扰 RPS：向内螺旋收敛")]:
    ax.plot(tri_x, tri_y, color=NAVY, lw=1.6)
    for x0, col in [([0.65, 0.25, 0.10], BURGUNDY), ([0.48, 0.36, 0.16], TEAL)]:
        Y = solve_rep(A_mat, x0)
        tx, ty = to_tri(Y)
        ax.plot(tx, ty, color=col, lw=1.5)
        ax.scatter([tx[0]], [ty[0]], color=col, s=26)
    cx, cy = to_tri(np.array([1/3, 1/3, 1/3]))
    ax.scatter([cx], [cy], color=OCHRE, s=45, zorder=5)
    ax.text(-0.04, -0.06, r"$e_1$", fontsize=10); ax.text(1.01, -0.06, r"$e_2$", fontsize=10)
    ax.text(0.48, np.sqrt(3)/2 + 0.03, r"$e_3$", fontsize=10)
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_title(title, fontsize=10.5, pad=6)

plt.tight_layout(w_pad=1.5)
save_fig(fig, "gt_replicator_simplex")
plt.close(fig)
print("Saved gt_replicator_simplex.pdf")
'''),
    ],

    # =========================================================================
    # Part 20: 金融数学
    # =========================================================================
    "20_financial_mathematics.ipynb": [
        ("md", "# 第二十部分实验：金融数学（Financial Mathematics）\n\n本实验对应第二十部分内容，通过 Python 计算并绘制三资产马科维茨均值--方差有效前沿与资本市场线（CML），以及 Black--Scholes 欧式看涨期权价格与 $\\Delta$/$\\Gamma$ 希腊字母曲线，导出矢量 PDF 插图至 `assets/figures/`。"),
        ("code", STYLE_SETUP),
        ("md", "## 实验 1：马科维茨均值--方差有效前沿与资本市场线（CML）"),
        ("code", r'''mu = np.array([0.08, 0.12, 0.16])
Sigma = np.array([
    [0.0225, 0.0080, 0.0060],
    [0.0080, 0.0400, 0.0150],
    [0.0060, 0.0150, 0.0784],
])
rf = 0.03
invS = np.linalg.inv(Sigma)
ones = np.ones(3)
A = ones @ invS @ ones
B = ones @ invS @ mu
C = mu @ invS @ mu
D = A * C - B**2

# 有效前沿解析解 sigma(mu_p)
mu_grid = np.linspace(0.06, 0.19, 300)
sig_grid = np.sqrt((A * mu_grid**2 - 2 * B * mu_grid + C) / D)
mu_gmv = B / A
sig_gmv = np.sqrt(1.0 / A)
# 切点组合 (最大夏普比率)
w_tan = invS @ (mu - rf * ones)
w_tan /= np.sum(w_tan)
mu_tan = w_tan @ mu
sig_tan = np.sqrt(w_tan @ Sigma @ w_tan)
sharpe = (mu_tan - rf) / sig_tan

fig, ax = plt.subplots(figsize=(6.8, 4.1))
ax.plot(sig_grid[mu_grid >= mu_gmv] * 100, mu_grid[mu_grid >= mu_gmv] * 100, color=NAVY, lw=2.2, label="马科维茨有效前沿")
ax.plot(sig_grid[mu_grid < mu_gmv] * 100, mu_grid[mu_grid < mu_gmv] * 100, color=SLATE, ls=":", lw=1.3, label="无效下支")
s_cml = np.linspace(0, 0.30, 100)
ax.plot(s_cml * 100, (rf + sharpe * s_cml) * 100, color=BURGUNDY, ls="--", lw=1.7, label=rf"资本市场线 CML ($\mathrm{{Sharpe}}={sharpe:.2f}$)")
ax.scatter([sig_gmv * 100], [mu_gmv * 100], color=TEAL, s=50, zorder=5, label="全局最小方差组合 GMV")
ax.scatter([sig_tan * 100], [mu_tan * 100], color=BURGUNDY, s=55, zorder=6, label="市场切点组合 $M$")
ax.scatter(np.sqrt(np.diag(Sigma)) * 100, mu * 100, color=OCHRE, marker="^", s=45, zorder=5, label="单个风险资产")
ax.set_xlabel(r"组合波动率 $\sigma_p$（\%）"); ax.set_ylabel(r"组合期望收益率 $\mu_p$（\%）")
ax.set_title(r"马科维茨均值--方差前沿与资本市场线（$r_{\mathrm{f}}=3\%$）", fontsize=10.5)
ax.legend(frameon=False, fontsize=8.3, loc="lower right")
clean_axes(ax)
save_fig(fig, "fin_efficient_frontier_cml")
plt.close(fig)
print("Saved fin_efficient_frontier_cml.pdf")
'''),
        ("md", "## 实验 2：Black--Scholes 欧式看涨期权价值与 Delta / Gamma 曲线"),
        ("code", r'''from scipy.stats import norm

K, r, sigma = 100.0, 0.04, 0.25
S = np.linspace(60, 145, 300)

def bs_call_greeks(S_arr, T):
    d1 = (np.log(S_arr / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    price = S_arr * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    delta = norm.cdf(d1)
    gamma = norm.pdf(d1) / (S_arr * sigma * np.sqrt(T))
    return price, delta, gamma

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.8, 3.8))
ax1.plot(S, np.maximum(S - K, 0), color=SLATE, ls=":", lw=1.5, label=r"到期收益 $(S-K)^+$")
for T, col, ls in [(0.25, TEAL, "--"), (1.0, NAVY, "-")]:
    c_val, _, _ = bs_call_greeks(S, T)
    ax1.plot(S, c_val, color=col, ls=ls, lw=1.9, label=rf"Black--Scholes ($T={T}$ 年)")
ax1.set_xlabel(r"标的资产价格 $S$"); ax1.set_ylabel(r"看涨期权价格 $C$")
ax1.set_title(r"欧式看涨期权价格与时间价值（$K=100,\sigma=25\%$）", fontsize=10.2)
ax1.legend(frameon=False, fontsize=8.5)
clean_axes(ax1)

_, d_short, g_short = bs_call_greeks(S, 0.25)
_, d_long, g_long = bs_call_greeks(S, 1.0)
ax2.plot(S, d_long, color=NAVY, lw=1.9, label=r"$\Delta$ ($T=1.0$)")
ax2.plot(S, d_short, color=TEAL, ls="--", lw=1.7, label=r"$\Delta$ ($T=0.25$)")
ax2_r = ax2.twinx()
ax2_r.plot(S, g_short, color=BURGUNDY, ls="-.", lw=1.6, label=r"$\Gamma$ ($T=0.25$)")
ax2_r.spines["top"].set_visible(False)
ax2.set_xlabel(r"标的资产价格 $S$"); ax2.set_ylabel(r"Delta ($\Delta$)", color=NAVY)
ax2_r.set_ylabel(r"Gamma ($\Gamma$)", color=BURGUNDY)
ax2.set_title(r"平值附近 Delta 跃升与 Gamma 尖峰", fontsize=10.2)
lines1, labels1 = ax2.get_legend_handles_labels()
lines2, labels2 = ax2_r.get_legend_handles_labels()
ax2.legend(lines1 + lines2, labels1 + labels2, frameon=False, fontsize=8.3, loc="center right")
clean_axes(ax2)

plt.tight_layout(w_pad=1.8)
save_fig(fig, "fin_bs_price_greeks")
plt.close(fig)
print("Saved fin_bs_price_greeks.pdf")
'''),
    ],
})


def main() -> None:
    NOTEBOOKS_DIR.mkdir(parents=True, exist_ok=True)
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    os.environ["MPLBACKEND"] = "Agg"

    for filename, cells in NOTEBOOKS.items():
        nb_path = NOTEBOOKS_DIR / filename
        nb = make_nb(cells)
        print(f"=== Building & Executing {filename} (kernel=web3) ===")
        client = NotebookClient(nb, timeout=180, kernel_name="web3", resources={"metadata": {"path": str(NOTEBOOKS_DIR)}})
        client.execute()
        with nb_path.open("w", encoding="utf-8") as f:
            nbformat.write(nb, f)
        print(f"OK: {nb_path}")

    pdfs = sorted(p.name for p in FIGURES_DIR.glob("*.pdf"))
    print(f"\nTotal PDF figures in assets/figures/: {len(pdfs)}")


if __name__ == "__main__":
    main()
