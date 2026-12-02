"""Figure 1 (workflow of the study) for the polymer morphology paper.
Straight horizontal/vertical arrows only, so no line crosses another line or a box.
Run: python make_fig1.py   (writes fig1_paper1.png)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from matplotlib import font_manager as fm

names = {f.name for f in fm.fontManager.ttflist}
FONT = next((n for n in ("Liberation Serif", "Times New Roman", "DejaVu Serif") if n in names), "serif")
plt.rcParams["font.family"] = FONT
FS = 6.6
DARK, MID, WHITE = "#d4d4d4", "#ececec", "#ffffff"

def canvas(w_px, h_px):
    fig = plt.figure(figsize=(w_px / 300, h_px / 300), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    return fig, ax

def box(ax, cx, y, w, h, text, fill=WHITE):
    ax.add_patch(FancyBboxPatch((cx - w / 2, y), w, h, boxstyle="round,pad=0,rounding_size=0.012",
                                fc=fill, ec="#222", lw=0.7, zorder=3))
    ax.text(cx, y + h / 2, text, ha="center", va="center", fontsize=FS, zorder=4, linespacing=1.25)

def line(ax, pts, arrow=True, dashed=False):
    xs, ys = zip(*pts)
    ls = (0, (3, 2.2)) if dashed else "-"
    ax.plot(xs[:-1] if arrow else xs, ys[:-1] if arrow else ys, color="#222", lw=0.8, ls=ls,
            solid_capstyle="butt", zorder=2)
    if arrow:
        ax.annotate("", xy=pts[-1], xytext=pts[-2],
                    arrowprops=dict(arrowstyle="-|>", color="#222", lw=0.8, shrinkA=0, shrinkB=0,
                                    mutation_scale=7, ls="-"), zorder=5)
        ax.plot([pts[-2][0], pts[-1][0]], [pts[-2][1], pts[-1][1]], color="#222", lw=0.8, ls=ls, zorder=2)

# ---------------- Paper 1 ----------------
def paper1():
    fig, ax = canvas(2152, 1030)
    w, h = 0.215, 0.215
    r1y, r2y, r3y = 0.745, 0.405, 0.05
    xs = [0.12, 0.37, 0.62, 0.87]
    t = ["Physics model\nCahn–Hilliard (blends)\nOhta–Kawasaki (BCP)\nOrnstein–Zernike (one phase)",
         "Micrograph model\ninterfaces, contrast,\nshading, blur, noise",
         "Labelled dataset\n3000 images, 5 classes\nmasks, L and ψ",
         "Split 70/15/15\nstratified by class"]
    fills = [DARK, MID, MID, WHITE]
    for cx, tt, f in zip(xs, t, fills):
        box(ax, cx, r1y, w, h, tt, f)
    for a, b in zip(xs[:-1], xs[1:]):
        line(ax, [(a + w / 2, r1y + h / 2), (b - w / 2, r1y + h / 2)])
    # tasks
    tw, th = 0.27, 0.215
    tx = [0.19, 0.50, 0.81]
    tt = ["Task 1: morphology class\nRandom forest (features)\nCompact CNN\nMobileNetV2 (transfer)",
          "Task 2: phase segmentation\nOtsu, smoothed Otsu,\nSauvola vs U-Net",
          "Task 3: quantities\narea fraction ψ\ndomain spacing L = 2π/$\\langle q\\rangle$"]
    for cx, s in zip(tx, tt):
        box(ax, cx, r2y, tw, th, s)
    # split -> bus -> tasks (one trunk, three T-drops, no crossings)
    busy = (r1y + r2y + th) / 2
    line(ax, [(xs[3], r1y), (xs[3], busy)], arrow=False)
    line(ax, [(tx[0], busy), (xs[3], busy)], arrow=False)
    for cx in tx:
        line(ax, [(cx, busy), (cx, r2y + th)])
    # task 2 -> task 3
    line(ax, [(tx[1] + tw / 2, r2y + th / 2), (tx[2] - tw / 2, r2y + th / 2)])
    # evaluation
    ew = 0.88
    box(ax, 0.50, r3y, ew, 0.17,
        "Evaluation: accuracy, macro-F1, IoU, Dice, errors in ψ and L, robustness to noise,\n"
        "Grad-CAM explanations, model size and CPU latency", MID)
    for cx in tx:
        line(ax, [(cx, r2y), (cx, r3y + 0.17)])
    fig.savefig("fig1_paper1.png", dpi=300, facecolor="white"); plt.close(fig)

if __name__ == "__main__":
    paper1()
