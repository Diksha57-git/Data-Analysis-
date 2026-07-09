import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

'''
Plot a new line of best fit just using the data from year 2000 through the most recent year in the dataset. 
Make the line also go through the year 2050 to predict the sea level rise in 2050 if the rate of rise continues as it has since the year 2000.
The x label should be Year, the y label should be Sea Level (inches), and the title should be Rise in Sea Level.
'''
def draw_plot():
    # Read data from file
    df=pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    fig,ax=plt.subplots()
    ax.scatter(df["Year"],df["CSIRO Adjusted Sea Level"])
    ax.set_xlabel("Year")
    ax.set_ylabel("CSIRO Adjusted Sea Level")

    # Create first line of best fit
    result = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    x = np.arange(df["Year"].min(), 2051)
    y = result.slope * x + result.intercept
    ax.plot(x, y, color="red")

    # Create second line of best fit
    df_2000 = df[df["Year"] >= 2000]
    result_2000=linregress(df_2000["Year"],df_2000["CSIRO Adjusted Sea Level"])
    x_2000=np.arange(2000,2051)
    y_2000=result_2000.slope * x_2000 + result_2000.intercept
    ax.plot(x_2000,y_2000,color="yellow")

    # Add labels and title
    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()