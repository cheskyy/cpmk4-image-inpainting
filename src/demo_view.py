"""Plots shared by the live demo cells. No inference or file writes here."""

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np


def show_frames(frames, mask=None):
    """Show an optional 128 px detail at the upper edge of the actual hole."""
    n = len(frames)
    rows = 1 if mask is None else 2
    fig, axes = plt.subplots(rows, n, figsize=(min(3.25 * n, 14), rows * 3.3),
                             squeeze=False, layout="constrained")
    if mask is not None:
        y = np.flatnonzero(mask.any(axis=1))[0]
        xs = np.flatnonzero(mask[y])
        x = xs[len(xs) // 2]
        left, top = np.clip([x - 64, y - 64], 0, 384)
    for i, (title, frame) in enumerate(frames.items()):
        ax = axes[0, i]
        ax.set_title(title, fontsize=12, weight="bold", color="#183951")
        ax.imshow(frame, cmap="gray", vmin=0, vmax=255)
        if mask is not None:
            ax.add_patch(Rectangle((left - .5, top - .5), 128, 128, fill=False,
                                   linewidth=1.4, edgecolor="#ffbb38"))
            axes[1, i].imshow(frame[top:top+128, left:left+128], interpolation="nearest")
    for ax in axes.flat:
        ax.axis("off")
    plt.show()
    plt.close(fig)


def survey_plot(rows):
    methods = ["lama", "migan", "telea"]
    titles = ["LaMa", "MI-GAN", "Telea"]
    colors = ["#177c79", "#305781", "#b56132"]
    values = np.array([[int(row[m]) for m in methods] for row in rows])
    votes = values[:-1]
    totals = votes.sum(axis=0)
    assert [r["question"] for r in rows] == [f"Q{i:02}" for i in range(1, 11)] + ["Total"]
    assert np.array_equal(values[-1], totals)
    n = int(votes[0].sum())
    assert n > 0 and np.all(votes >= 0) and np.all(votes.sum(axis=1) == n)
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")
    fig.suptitle(f"{n} respons lengkap   /   {totals.sum()} pilihan", fontsize=16, weight="bold")
    bars = a.barh(titles, totals, color=colors, height=.48)
    labels = [f"{v}  ({v/totals.sum():.1%})".replace(".", ",") for v in totals]
    a.bar_label(bars, labels=labels, padding=6, fontsize=11)
    a.set_xlim(0, max(totals) * 1.45)
    a.set_title("Total suara per metode", loc="left", pad=10)
    offset = np.zeros(len(votes), dtype=int)
    for color, col in zip(colors, votes.T):
        bars = b.barh([r["question"] for r in rows[:-1]], col, left=offset, color=color)
        b.bar_label(bars, labels=[str(v) if v else "" for v in col],
                    label_type="center", color="white", weight="bold")
        offset += col
    b.set_title("Suara per foto", loc="left", pad=10)
    b.set_xlim(0, n)
    for ax in (a, b):
        ax.invert_yaxis()
        ax.set_xticks([])
        ax.tick_params(left=False)
        ax.spines[:].set_visible(False)
    plt.show()
    plt.close(fig)
