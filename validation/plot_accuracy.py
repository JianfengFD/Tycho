"""Plot the two three-dimensional DE440s comparisons for the 2020 calendar year."""
from pathlib import Path
import os
import tempfile

import numpy as np

HERE = Path(__file__).resolve().parent


def plot():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FixedLocator

    d = np.genfromtxt(HERE / "solar_accuracy.csv", delimiter=",", names=True)
    days = d["day_tdb"]
    assert np.array_equal(days, np.arange(367))
    blue, orange, text = "#126E9F", "#CF5A18", "#273B52"
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.45,
                         "pdf.fonttype": 42, "ps.fonttype": 42,
                         "axes.labelcolor": text, "axes.edgecolor": "#76899A",
                         "xtick.color": text, "ytick.color": text,
                         "axes.spines.right": False, "axes.spines.top": False,
                         "axes.linewidth": .72, "lines.solid_capstyle": "round"})
    fig, ax = plt.subplots(figsize=(6.58, 2.61))
    fig.subplots_adjust(left=.097, right=.855, bottom=.199, top=.951)
    ax.set_xlim(0, 368)
    ax.set_ylim(0, .63)
    ax.xaxis.set_major_locator(FixedLocator([0, 60, 120, 180, 240, 300, 366]))
    ax.set_yticks(np.arange(7) * .1)
    ax.tick_params(length=2.5, width=.65, labelsize=8.3, pad=3)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#D4DFEA", lw=.6)
    for field, color, label in (
            ("earth_ssb_km", blue, "Earth relative to the Solar System barycentre"),
            ("moon_geocentric_km", orange, "Moon relative to Earth")):
        values = d[field]
        ax.plot(days, values, color=color, lw=1.55, label=label)
        ax.scatter(days[-1], values[-1], s=10.5, color=color, zorder=4, clip_on=False)
        ax.annotate(f"{values[-1]:.3f} km", (days[-1], values[-1]),
                    xytext=(5, 0), textcoords="offset points", ha="left", va="center",
                    color=color, fontsize=8.3, fontweight="bold", annotation_clip=False)
    ax.set_ylabel("3D position error (km)", labelpad=4, fontsize=9)
    ax.set_xlabel("Days since 1 January 2020", labelpad=3, fontsize=9)
    ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="none",
              framealpha=1., borderaxespad=.35, fontsize=8.55,
              labelcolor="#151D25", handlelength=2.15, handletextpad=.7)
    fig.savefig(HERE / "solar_accuracy.pdf", metadata={"CreationDate": None})
    plt.close(fig)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=HERE) as tmp:
        os.environ["MPLCONFIGDIR"] = tmp
        os.environ["XDG_CACHE_HOME"] = tmp
        plot()
