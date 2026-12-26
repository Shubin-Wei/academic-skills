"""The two plots of references/revisions.md (simulated data): the same nine parks before and after the revision.

    python make_revision_plots.py   # writes skills/academic-report/assets/revisions/plot_before.png, plot_after.png
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parents[3] / "skills" / "academic-report" / "assets" / "revisions"
plt.rcParams.update({"font.family": ["Times New Roman", "SimSun", "Noto Serif CJK SC"], "font.size": 10.5,
                     "axes.unicode_minus": False})
# name, area (ha), cooling distance (m), with a lake
PARKS = [("公园 A", 48, 420, True), ("公园 B", 35, 260, False), ("公园 C", 26, 370, True),
         ("公园 D", 18, 210, False), ("公园 E", 12, 300, True), ("公园 F", 8, 150, False),
         ("公园 G", 5, 215, True), ("公园 H", 3, 95, False), ("公园 I", 2, 60, False)]


def before():
    """The table drawn again: two unrelated columns, one row per park."""
    fig, axes = plt.subplots(1, 2, figsize=(5.8, 3.4), dpi=200, sharey=True)
    rows = range(len(PARKS), 0, -1)
    for ax, k, label in zip(axes, (1, 2), ("面积（ha）", "降温距离（m）")):
        ax.plot([p[k] for p in PARKS], rows, "o", color="#5b7a99")
        ax.set_xlabel(label)
        ax.set_xlim(0)
        ax.grid(axis="x", color="0.88")
    axes[0].set_yticks(list(rows), [p[0] for p in PARKS])
    axes[0].set_title("(a) 公园面积", fontsize=10.5)
    axes[1].set_title("(b) 降温距离", fontsize=10.5)
    fig.tight_layout()
    fig.savefig(OUT / "plot_before.png")


def after():
    """One question on two axes: does the cooling distance grow with the area?"""
    fig, ax = plt.subplots(figsize=(4.6, 3.2), dpi=200)
    for lake, marker, color, label in ((True, "o", "#1f5fa8", "有湖面"), (False, "s", "#c0392b", "无湖面")):
        sel = [p for p in PARKS if p[3] == lake]
        ax.plot([p[1] for p in sel], [p[2] for p in sel], marker, color=color, ms=6, label=label)
    for name, area, dist, _ in PARKS:
        ax.annotate(name, (area, dist), (8, -3), textcoords="offset points", fontsize=9)
    ax.set(xlabel="面积（ha）", ylabel="降温距离（m）", xlim=(0, 56), ylim=(0, 500))
    ax.tick_params(direction="in")
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT / "plot_after.png")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    before()
    after()
