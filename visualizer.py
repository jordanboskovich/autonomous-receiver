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

    TODO: arr = np.zeros((width, length)); arr[y, x] = value for each (x, y).
          Note [row = y, col = x]: imshow puts rows on the vertical axis.
    """
    raise NotImplementedError


def plot_route(scenario, threat: dict, result, title: str = None, save_path: str = None,
               compare_result=None):
    """Draw one scenario: field, threat heatmap, defenders, receiver, target, path.

    TODO:
    - fig, ax = plt.subplots(figsize=(12, 6))
    - ax.imshow(threat_to_array(...), origin='lower', cmap='Reds', extent=(0, L, 0, W))
    - yard lines: an ax.axvline every 10 ft (light gray)
    - defenders: ax.scatter as red 'x' markers, each labeled with bot_id (ax.annotate)
    - receiver start: blue circle; target: green star
    - path: xs, ys from result.path, ax.plot(..., 'b-'); shift by +0.5 to center in cells
    - compare_result (optional): plot a second path dashed, e.g. Dijkstra vs A*
    - title: scenario name + cost + nodes expanded
    - save_path given -> fig.savefig(save_path, dpi=150, bbox_inches='tight');
      otherwise plt.show()
    """
    raise NotImplementedError


def plot_benchmark(df, x_col: str, y_cols: list, title: str, save_path: str):
    """Line plot for the benchmark results (e.g. time vs grid size, one line per algorithm).

    TODO: for each col in y_cols: ax.plot(df[x_col], df[col], marker='o', label=col);
          add axis labels and a legend; savefig.
    """
    raise NotImplementedError
