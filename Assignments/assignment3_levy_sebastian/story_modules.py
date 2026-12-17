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

    Returns
    axes containing box plot and data statistics.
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

def create_scatterplot(ax, data, legend=None, xaxis=None, yaxis=None, title=None):
    """
    Creates a scatter plot from paired numerical data, optionally grouped by category.

    Parameters
    ax: matplotlib axes on which to draw scatter plot.
    data: list containing x values, y values, and optional category values.
    legend: optional dictionary containing category labels and corresponding colours.
    xaxis: optional string for labeling x-axis.
    yaxis: optional string for labeling y-axis.
    title: optional string for labeling title.

    Returns
    axes containing scatter plot.
    """
    if legend==None:
        ax.scatter(data[0],data[1],alpha=0.6)
    else:
        for key in legend:
            x_val =  data[0][data[2] == key]
            y_val =  data[1][data[2] == key]
            plot_df = pd.DataFrame({"x":x_val,"y":y_val})
            plot_df.dropna(inplace=True)
            ax.scatter(plot_df["x"],plot_df["y"], alpha=0.6, color=legend[key], label=f"{key} (n={plot_df.shape[0]})")
    ax.set_title(title)
    ax.set_xlabel(xaxis)
    ax.set_ylabel(yaxis)
    ax.grid(alpha=0.4)
    ax.legend(title="Habitable Zone")
    return ax