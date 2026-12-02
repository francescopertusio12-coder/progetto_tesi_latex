"""Barre dei colori per i contour di Fluent, ricostruite campionando la barra originale."""
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap, Normalize
from cmap import colorbar

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
    "font.size": 8, "xtick.labelsize": 7.5, "axes.linewidth": 0.5,
    "xtick.major.width": 0.5, "xtick.direction": "out",
})

def make(img, r_top, r_bot, v_top, v_bot, ticks, label, out, length):
    a = np.asarray(Image.open(img))
    cols, vals = colorbar(a, r_top, r_bot, v_top, v_bot)
    order = np.argsort(vals)                       # dal minimo al massimo
    cmap = ListedColormap(cols[order] / 255.0)
    fig = plt.figure(figsize=(length + 0.5, 0.42))
    ax = fig.add_axes([0.25 / (length + 0.5), 0.55, length / (length + 0.5), 0.28])
    vmin, vmax = min(v_top, v_bot), max(v_top, v_bot)
    grad = np.linspace(vmin, vmax, 512)[None, :]
    ax.imshow(grad, aspect="auto", cmap=cmap, extent=(vmin, vmax, 0, 1), interpolation="bilinear")
    ax.set_xlim(vmin, vmax); ax.set_yticks([])
    ax.set_xticks(ticks)
    ax.set_xticklabels([(f"$-{abs(t):.1f}$" if t < -1e-9 else f"${abs(t):.1f}$") for t in ticks])
    ax.tick_params(axis="x", length=2.5, pad=1.5)
    for sp in ax.spines.values(): sp.set_linewidth(0.5)
    ax.set_title(label, fontsize=9, pad=2)
    fig.savefig(out, bbox_inches="tight", pad_inches=0.01)
    print("scritto", out, "range", vals.min(), vals.max())

make("cp_alto.png", 595.5, 1245.5, 0.6, -1.0, [-1.0, -0.8, -0.6, -0.4, -0.2, 0.0, 0.2, 0.4, 0.6], r"$C_p$", "fig_cbar_cp.pdf", 2.6)
make("mach05.png", 598.5, 1242.0, 1.4, 0.7, [0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4], r"$M$", "fig_cbar_mach.pdf", 2.6)
