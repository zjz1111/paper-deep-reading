"""Regenerate the optional vector figure with Matplotlib."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def signal(x, width):
    return 0.2 + 0.8 / (1 + 4 * (x / width) ** 2)


x = np.linspace(-6, 6, 601)
fig, ax = plt.subplots(figsize=(7.5, 2.6))
teal, orange, ink = "#00786F", "#CA582F", "#243C50"
ax.axhline(0.6, color="#94AAB9", lw=1.2, ls=(0, (4, 4)))
for width, color in [(2, teal), (4, orange)]:
    ax.plot(x, signal(x, width), color=color, lw=2.5, label=rf"$\Gamma={width}$ MHz")
ax.vlines([-2, 2], 0.2, 0.6, color=orange, ls=":", lw=1.2)
ax.scatter([-2, 2], [0.6, 0.6], s=55, color=orange, edgecolor="white", zorder=5)
ax.annotate(
    "", (2, 0.36), (-2, 0.36), arrowprops=dict(arrowstyle="<->", color=ink, lw=1.4)
)
ax.text(0, 0.245, "4 MHz", color=ink, ha="center", fontsize=12)
ax.set(xlim=(-6, 6), ylim=(0.2, 1.05), yticks=[0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_xlabel("Detuning (MHz)", color=ink, fontsize=12)
ax.set_ylabel("Signal (a.u.)", color=ink, fontsize=12)
ax.tick_params(colors=ink, labelsize=11, length=3)
ax.spines[["right", "top"]].set_visible(False)
ax.spines[["bottom", "left"]].set_color("#94AAB9")
ax.legend(loc="upper right", frameon=False, fontsize=11, labelcolor=ink)
fig.tight_layout(pad=0.4)
fig.savefig(Path(__file__).with_name("lines.pdf"), metadata={"CreationDate": None})
