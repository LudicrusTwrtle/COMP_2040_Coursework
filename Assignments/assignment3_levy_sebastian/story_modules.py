import pandas as pd
import numpy as np
import math as m
from matplotlib import pyplot as plt

def create_boxplot(ax, data, cat, xaxis=None, yaxis=None, title=None):
    """
    Creates a two-tone box plot from grouped numerical data.

    Parameters
    ax: matplotlib axes on which to draw box plot.
    data: list containing of grouped data.
    cat: list containing category labels for each group.
    xaxis: optional string for labeling x-axis
    yaxis: optional string for labeling y-axis
    title: optional string for labeling title

    Returns the axes containing box plot
    """
    ax.boxplot(data,widths=0.4,
               boxprops={"color": "#37474F", "linewidth": 1.1},
               whiskerprops={"color": "#37474F", "linewidth": 1.25},
               capprops={"color": "#37474F", "linewidth": 1.25},
               medianprops={"color": "#263238", "linewidth": 1.75})
    for x_pos in range(len(cat)):
        stats,keys = boxplot_stats(data,cat)
        grp_pos = [x_pos + 0.8, x_pos + 1.2]
        ax.fill_between(grp_pos, stats[keys[x_pos]]["q1"], stats[keys[x_pos]]["median"],color="#7189A5")
        ax.fill_between(grp_pos, stats[keys[x_pos]]["median"], stats[keys[x_pos]]["q3"], color="#A8DADC")
    ax.set_title(title)
    ax.set_xticklabels(cat)
    ax.set_xticks(range(1,len(cat)+1))
    ax.set_xlabel(xaxis)
    ax.set_ylabel(yaxis)
    ax.grid(axis="y",alpha=0.6)
    return ax, stats

def boxplot_stats(data,categories):
    data_stats = dict()
    keys = [grp.split("\n")[0] for grp in categories]
    for key, grp_val in zip(keys,data):
            q1, median, q3 = np.percentile(grp_val, [25, 50, 75])
            data_stats[key] = {"n_samples": len(grp_val),
                                          "mean": np.mean(grp_val),
                                          "std": np.std(grp_val),
                                          "min": min(grp_val),
                                          "q1": q1,
                                          "median": median,
                                          "q3": q3,
                                          "max": max(grp_val),
                                          "IQR": q3-q1,
                                          }
    return data_stats,keys