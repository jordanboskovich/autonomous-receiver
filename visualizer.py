"""
visualizer.py - static matplotlib plots of a planned route.

Kept separate from the planning code (Risk 3): the pathfinder never imports
matplotlib, so the benchmarks stay fast.
"""

import matplotlib
import matplotlib.pyplot as plt
import numpy as np


def threat_to_array(threat: dict, length: int, width: int) -> np.ndarray:
    """Turn the threat dict into a (width x length) numpy array for imshow.

    Rows are y and columns are x: imshow draws row 0 at the bottom (with
    origin='lower'), so arr[y, x] lines up with the field picture.
    """
    arr = np.zeros((width, length))
    for (x, y), value in threat.items():
        arr[y, x] = value
    return arr


def _draw_path(ax, result, style, label):
    """Plot one SearchResult's path. +0.5 puts the line in the CENTER of each 1 ft cell."""
    if not result or not result.path:
        return
    xs = [x + 0.5 for x, _ in result.path]
    ys = [y + 0.5 for _, y in result.path]
    ax.plot(xs, ys, style, linewidth=2,
            label=f"{label}: cost {result.cost:.1f}, {result.expanded} expanded")


def plot_route(scenario, threat: dict, result, title: str = None, save_path: str = None,
               compare_result=None):
    """Draw one scenario: field, threat heatmap, defenders, receiver, target, path."""
    L, W = scenario.length, scenario.width
    fig, ax = plt.subplots(figsize=(12, 6))

    # Threat heatmap. extent maps array cells onto field feet, so cell (x, y)
    # covers the square x..x+1, y..y+1.
    im = ax.imshow(threat_to_array(threat, L, W), origin="lower", cmap="Reds",
                   extent=(0, L, 0, W), alpha=0.8)
    fig.colorbar(im, ax=ax, label="threat penalty", fraction=0.025)

    # Yard lines every 10 ft, like a real field.
    for x in range(0, L + 1, 10):
        ax.axvline(x, color="lightgray", linewidth=0.8, zorder=0)

    # Defenders: red X plus their id.
    for d in scenario.defenders:
        cx, cy = d.cell()
        ax.scatter(cx + 0.5, cy + 0.5, marker="x", color="darkred", s=80, zorder=3)
        ax.annotate(d.bot_id, (cx + 0.5, cy + 0.5), textcoords="offset points",
                    xytext=(5, 5), fontsize=8, color="darkred")

    # Receiver start (blue circle) and target catch cell (green star).
    rx, ry = scenario.receiver.cell()
    ax.scatter(rx + 0.5, ry + 0.5, marker="o", color="blue", s=80, zorder=4, label="receiver")
    tx, ty = scenario.target
    ax.scatter(tx + 0.5, ty + 0.5, marker="*", color="green", s=200, zorder=4, label="target")

    # Routes: A* solid blue; optional Dijkstra dashed orange on top for comparison.
    _draw_path(ax, result, "b-", "A*")
    _draw_path(ax, compare_result, "--", "Dijkstra")

    ax.set_xlim(0, L)
    ax.set_ylim(0, W)
    ax.set_aspect("equal")
    ax.set_xlabel("downfield (ft)")
    ax.set_ylabel("sideline to sideline (ft)")
    if title is None:
        title = f"{scenario.name}: cost {result.cost:.1f}, {result.expanded} states expanded"
    ax.set_title(title)
    ax.legend(loc="upper right", fontsize=8)

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
        plt.close(fig)   # free memory when making many plots in a row (make demo)
    else:
        plt.show()


def plot_benchmark(df, x_col: str, y_cols: list, title: str, save_path: str):
    """Line plot for the benchmark results (e.g. time vs grid size, one line per algorithm)."""
    fig, ax = plt.subplots(figsize=(7, 4))
    for col in y_cols:
        ax.plot(df[x_col], df[col], marker="o", label=col)
    ax.set_xlabel(x_col)
    ax.set_ylabel(", ".join(y_cols))
    ax.set_title(title)
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
