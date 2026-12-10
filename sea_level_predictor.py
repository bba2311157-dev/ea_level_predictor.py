import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import linregress


def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], label="Observed Data")

    # Create first line of best fit (all data through 2050)
    res_all = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    years_all = pd.Series(range(int(df["Year"].min()), 2051))
    ax.plot(
        years_all,
        res_all.intercept + res_all.slope * years_all,
        "r",
        label="Best Fit: 1880-2050",
    )

    # Create second line of best fit (2000 through most recent year, projected to 2050)
    df_recent = df[df["Year"] >= 2000]
    res_recent = linregress(
        df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"]
    )
    years_recent = pd.Series(range(2000, 2051))
    ax.plot(
        years_recent,
        res_recent.intercept + res_recent.slope * years_recent,
        "g",
        label="Best Fit: 2000-2050",
    )

    # Add labels and title
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")
    ax.legend()

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig("sea_level_plot.png")
    return plt.gca()
