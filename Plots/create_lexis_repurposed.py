from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle


def main() -> None:
    fig, ax = plt.subplots(figsize=(9.5, 6.3))

    x_min, x_max = 1900, 2035
    y_min, y_max = 0, 99
    cohort_start, cohort_end = 1928, 1967

    # Background age bands for the exposure and outcome windows.
    ax.add_patch(
        Rectangle(
            (x_min, 18),
            x_max - x_min,
            32,
            facecolor="#F2B7A8",
            edgecolor="none",
            alpha=0.95,
            zorder=0,
        )
    )
    ax.add_patch(
        Rectangle(
            (x_min, 55),
            x_max - x_min,
            10,
            facecolor="#94D0CB",
            edgecolor="none",
            alpha=0.95,
            zorder=0,
        )
    )

    # Birth cohort band for those born between 1928 and 1967.
    cohort_band = Polygon(
        [(cohort_start, 0), (cohort_end, 0), (x_max, x_max - cohort_end), (x_max, x_max - cohort_start)],
        closed=True,
        facecolor="#3D5967",
        edgecolor="none",
        alpha=0.75,
        zorder=2,
    )
    ax.add_patch(cohort_band)

    # Soft flanking bands to mimic the reference figure's shading.
    left_shade = Polygon(
        [(1910, 0), (cohort_start, 0), (x_max, x_max - cohort_start), (x_max, 99)],
        closed=True,
        facecolor="#536E7A",
        edgecolor="none",
        alpha=0.45,
        zorder=1,
    )
    right_shade = Polygon(
        [(cohort_end, 0), (1985, 0), (x_max, 50), (x_max, x_max - cohort_end)],
        closed=True,
        facecolor="#536E7A",
        edgecolor="none",
        alpha=0.45,
        zorder=1,
    )
    ax.add_patch(left_shade)
    ax.add_patch(right_shade)

    # Survey windows at the right edge.
    wave_color = "#F26B4F"
    ax.add_patch(Rectangle((2010.5, 50), 0.9, 49, facecolor=wave_color, edgecolor="none", zorder=3))
    ax.add_patch(Rectangle((2016.0, 50), 0.9, 49, facecolor=wave_color, edgecolor="none", zorder=3))

    for y in [18, 50, 55, 65]:
        ax.axhline(y, color="#FFFFFF", linewidth=1.2, alpha=0.85, zorder=4)

    # Labels.
    ax.text(1918, 34, "Life histories (18-50)", fontsize=13, weight="bold", va="center")
    ax.text(1916, 60, "Health outcomes (55-65)", fontsize=13, weight="bold", va="center")
    ax.text(1984, 34, "Cohorts\n(born 1928-1967)", fontsize=13, weight="bold", rotation=56, va="center", ha="center")
    ax.text(2010.95, 74.5, "SHARE III", fontsize=10, weight="bold", rotation=90, va="center", ha="right")
    ax.text(2016.45, 74.5, "SHARE IV", fontsize=10, weight="bold", rotation=90, va="center", ha="right")

    ax.set_xlim(1895, 2035)
    ax.set_ylim(-2, 100)
    ax.set_xlabel("Year", fontsize=12)

    y_ticks = list(range(0, 100, 10))
    ax.set_yticks(y_ticks)
    ax.set_yticklabels([f"{tick} years old" for tick in y_ticks], fontsize=9)
    ax.set_xticks(list(range(1900, 2040, 10)))
    ax.tick_params(axis="x", labelsize=8)
    ax.tick_params(axis="y", length=0)

    ax.grid(axis="y", color="#E6E6E6", linewidth=1)
    ax.grid(False, axis="x")

    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color("#A0A0A0")

    fig.tight_layout()
    output_path = Path(__file__).with_name("lexis_repurposed.png")
    fig.savefig(output_path, dpi=200, bbox_inches="tight")


if __name__ == "__main__":
    main()
