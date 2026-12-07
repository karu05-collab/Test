import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

out_path = sys.argv[1]

# (label, change) - counts taken from the run of Kaggle_PD.py EDA section (lines 1-264)
steps = [
    ("Loaded file (accepted_2007_to_2018Q4.csv)", None, 151),
    ("+ issue_date (parsed from issue_d)", +1, None),
    ("+ random_date (practice variable)", +1, None),
    ("+ fico_weighted, last_fico_weighted", +2, None),
    ("- raw FICO range columns (x4)", -4, None),
    ("+ fico_category, last_fico_category", +2, None),
    ("- Leaked columns (post-issue info)", -38, None),
    ("- IDs / free text / constant / random_date", -6, None),
    ("- More than 50 unique values\n   (emp_title, title, zip_code, addr_state, earliest_cr_line)", -5, None),
    ("- sub_grade", -1, None),
    ("- More than 30% missing", -35, None),
    ("Final EDA data set (loans_04)", None, 68),
]

BLUE, ORANGE, GREY = "#257de0", "#f47230", "#8a8a8a"
TEXT, TEXT2, GRID = "#191919", "#666666", "#e5e5e5"

fig, ax = plt.subplots(figsize=(11, 6.2))
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

running = 0
y_positions = list(range(len(steps)))[::-1]  # first step at top
for (label, change, total), y in zip(steps, y_positions):
    if total is not None:
        running = total
        ax.barh(y, total, color=GREY, height=0.6)
        ax.text(total + 2, y, f"{total}", va="center", ha="left", fontsize=10, color=TEXT, fontweight="bold")
    else:
        start = running
        running += change
        left, width = min(start, running), abs(change)
        ax.barh(y, width, left=left, color=BLUE if change > 0 else ORANGE, height=0.6)
        ax.text(max(start, running) + 2, y, f"{change:+d}  -> {running}", va="center", ha="left", fontsize=9, color=TEXT)

ax.set_yticks(y_positions)
ax.set_yticklabels([s[0] for s in steps], fontsize=9, color=TEXT)
ax.set_xlim(0, 185)
ax.set_xlabel("Number of columns", color=TEXT2)
ax.xaxis.grid(True, color=GRID)
ax.yaxis.grid(False)
ax.set_axisbelow(True)
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color("#cccccc")
ax.tick_params(axis="x", colors=TEXT2)
ax.tick_params(axis="y", length=0)

ax.set_title("Variable waterfall through EDA: 151 columns loaded -> 68 in loans_04", loc="left", color=TEXT, fontsize=12)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=GREY, label="Total"), Patch(color=BLUE, label="Added"), Patch(color=ORANGE, label="Removed")],
          loc="lower right", frameon=False, fontsize=9)
fig.text(0.01, 0.01, "The hardship drop removes 0 columns: they were already dropped in the leakage step. "
         "Row count stays 733,451 throughout (rows are filtered before any columns change).", fontsize=8, color=TEXT2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(out_path, dpi=150)
print("saved", out_path)
