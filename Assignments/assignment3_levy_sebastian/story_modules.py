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
    for grp_val, x_pos in zip(data,range(len(cat))):
        q1, median, q3 = np.percentile(grp_val, [25, 50, 75])
        grp_pos = [x_pos + 0.8, x_pos + 1.2]
        ax.fill_between(grp_pos, q1, median,color="#7189A5")
        ax.fill_between(grp_pos, median, q3, color="#A8DADC")
    ax.set_title(title)
    ax.set_xticklabels(cat)
    ax.set_xticks(range(1,len(cat)+1))
    ax.set_xlabel(xaxis)
    ax.set_ylabel(yaxis)
    ax.grid(axis="y",alpha=0.6)
    return ax