"""
Survey analysis: willingness to pay and most-wanted features.

The counts below are the aggregated survey results (n = 36). To rerun on raw
responses, load your own anonymized CSV with pandas and replace the two
Series below with value_counts() of the matching columns.
"""
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

INK, MUTED, GRID, BAR = "#1a1a1a", "#6b6b6b", "#e6e6e6", "#1F3864"

willingness = pd.Series({
    "Would pay 2-3 coffees/month": 17,
    "Would pay more if content is good": 10,
    "Would pay 1 coffee/month": 5,
    "Would use only if free": 4,
    "Not interested": 0,
})
features = pd.Series({
    "Psychological support / therapy": 21,
    "Erasmus / visa support": 17,
    "Phone / laptop insurance": 14,
    "Fast cash after an earthquake": 9,
    "Women's health package": 4,
    "Online doctor": 2,
    "Student-home contents cover": 2,
    "Interview / career coach": 2,
    "Emergency button": 1,
    "Legal advice": 1,
    "Tuition-loss cover": 0,
    "Accident / hospital cash": 0,
}).sort_values()

N = int(willingness.sum())
assert N == 36 and int(features.sum()) == 73  # up to 3 picks per person


def hbar(series, title, subtitle, path, pct_base=None):
    fig, ax = plt.subplots(figsize=(8, 0.42 * len(series) + 1.6))
    ax.barh(series.index, series.values, height=0.55, color=BAR)
    for y, v in enumerate(series.values):
        label = f"{v}" if pct_base is None else f"{v}  ({v / pct_base:.0%})"
        ax.text(v + series.max() * 0.015, y, label, va="center", fontsize=9, color=INK)
    ax.set_xlim(0, series.max() * 1.18)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(axis="y", length=0, labelsize=9.5, labelcolor=INK)
    ax.tick_params(axis="x", labelsize=8.5, labelcolor=MUTED, color=GRID)
    fig.text(0.01, 0.97, title, fontsize=12, fontweight="bold", color=INK, va="top")
    fig.text(0.01, 0.915, subtitle, fontsize=9, color=MUTED, va="top")
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    fig.savefig(path, dpi=200)
    plt.close(fig)


hbar(willingness.sort_values(),
     f"{N - willingness['Would use only if free'] - willingness['Not interested']} of {N} respondents are open to paying",
     "Willingness to pay, n = 36 (single choice)",
     "charts/willingness_to_pay.png", pct_base=N)
hbar(features,
     "Services, not classic cover, drew the most votes",
     "Most wanted items, 73 picks (up to 3 per respondent)",
     "charts/most_wanted_features.png")

open_to_pay = N - willingness["Would use only if free"] - willingness["Not interested"]
print(f"Open to paying: {open_to_pay}/{N} = {open_to_pay / N:.1%}")
print(f"Top item share of respondents: {features.max() / N:.0%}")
