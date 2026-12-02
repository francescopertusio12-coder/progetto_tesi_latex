import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["cmr10"], "mathtext.fontset": "cm",
    "axes.formatter.use_mathtext": True, "axes.unicode_minus": False,
    "font.size": 9, "axes.labelsize": 9, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.direction": "in", "ytick.direction": "in",
})
N  = np.array([13.0, 16.0, 20.0, 27.558305])
CL = np.array([0.50046788, 0.50088068, 0.50063914, 0.49931053])
CD = np.array([0.027971902, 0.027909441, 0.027850696, 0.027756646])*1e4
ink = "#1a1a1a"
fig, axs = plt.subplots(1, 2, figsize=(5.9, 2.35))
for ax, y, yl, lim in [(axs[0], CL, r"$C_L$", (0.4985, 0.5015)), (axs[1], CD, r"$C_D$ [counts]", (277.0, 280.5))]:
    ax.plot(N, y, "-", color=ink, lw=1.0, zorder=2)
    ax.plot(N, y, "o", ms=4.5, mfc="white", mec=ink, mew=1.0, zorder=3)
    ax.set_xlim(10, 30)
    ax.set_xticks([10, 15, 20, 25, 30])
    ax.set_ylim(*lim)
    ax.set_xlabel(r"Number of cells [$\times 10^{6}$]")
    ax.set_ylabel(yl)
    ax.grid(True, color="#d9d9d9", lw=0.4); ax.set_axisbelow(True)
    ax.tick_params(top=True, right=True)
axs[0].set_yticks(np.round(np.arange(0.4985, 0.50151, 0.0005), 4)); axs[0].set_ylim(0.4985, 0.5015)
axs[0].yaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter("%.4f"))
axs[0].text(0.03, 0.95, "(a)", transform=axs[0].transAxes, va="top")
axs[1].text(0.03, 0.95, "(b)", transform=axs[1].transAxes, va="top")
fig.tight_layout(w_pad=2.0)
fig.savefig("fig_mesh_conv.pdf"); fig.savefig("fig_mesh_conv_preview.png", dpi=200)
print("ok")
