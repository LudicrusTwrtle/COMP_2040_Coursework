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
                                          "mean": np.round(np.mean(grp_val),4),
                                          "std": np.round(np.std(grp_val),4),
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
    data_stats = dict()
    if legend==None:
        ax.scatter(data[0],data[1],alpha=0.6)
    else:
        for key in legend:
            x_val =  data[0][data[2] == key]
            y_val =  data[1][data[2] == key]
            plot_df = pd.DataFrame({"x":x_val,"y":y_val})
            plot_df.dropna(inplace=True)
            if plot_df.empty:
                 continue
            data_stats[key] = scatter_stats(plot_df["x"].values,plot_df["y"].values)
            ax.scatter(plot_df["x"],plot_df["y"], alpha=0.6, color=legend[key], label=f"{key} (n={data_stats[key]["x"]["n_samples"]})")
    ax.set_title(title)
    ax.set_xlabel(xaxis)
    ax.set_ylabel(yaxis)
    ax.grid(alpha=0.4)
    ax.legend(title="Habitable Zone")
    return ax, data_stats

def scatter_stats(xdata,ydata):
     data_stats = dict()
     x_q1,x_median,x_q3 = np.percentile(xdata,[25,50,75])
     x_stats = {"n_samples": len(xdata),
                "mean": np.round(np.mean(xdata),4),
                "std": np.round(np.std(xdata),4),
                "min": min(xdata),
                "q1": x_q1,
                "median": x_median,
                "q3": x_q3,
                "max": max(xdata),
                "IQR": x_q3-x_q1,
     }
     y_q1,y_median,y_q3 = np.percentile(ydata,[25,50,75])
     y_stats = {"n_samples": len(ydata),
                "mean": np.round(np.mean(ydata),4),
                "std": np.round(np.std(ydata),4),
                "min": min(ydata),
                "q1": y_q1,
                "median": y_median,
                "q3": y_q3,
                "max": max(ydata),
                "IQR": y_q3-y_q1,
     }
     data_stats["x"] = x_stats
     data_stats["y"] = y_stats
     return data_stats