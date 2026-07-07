import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
df = pd.read_csv("fcc-forum-pageviews.csv", index_col='date', parse_dates=["date"])

# Clean data
low_cut_off=df['value'].quantile(0.025)
high_cut_off=df['value'].quantile(0.975)
df = df[(df['value']>=low_cut_off)& (df['value']<=high_cut_off)]

# Create a draw_line_plot function that uses Matplotlib to draw a line chart similar to
#  "examples/Figure_1.png". The title should be Daily freeCodeCamp Forum 
# Page Views 5/2016-12/2019. The label on the x axis should be Date and
#  the label on the y axis should be Page Views.

def draw_line_plot():
    fig, ax = plt.subplots(figsize=(12, 4))

    sns.lineplot(x=df.index, y='value', data=df, ax=ax, color='red')

    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('line_plot.png')
    return fig


#Create a draw_bar_plot function that draws a bar chart similar to "examples/Figure_2.png".
# It should show average daily page views for each month grouped by year. The legend should show month labels and 
# have a title of Months. On the chart, 
# the label on the x axis should be Years and the label on the y axis should be Average Page Views. 

def draw_bar_plot():
    df_bar_data = df.copy()

    df_bar_data['year'] = df_bar_data.index.year
    df_bar_data['month'] = df_bar_data.index.month

    result = df_bar_data.groupby(['year', 'month'])['value'].mean().unstack()
    fig, ax = plt.subplots(figsize=(10, 8))
    
    result.plot(kind='bar', ax=ax)
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')

    month_names = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    ax.legend(loc='upper left', title='Months', labels=month_names)

    # Save image and return fig (don't change this part)
    fig.savefig('bar_plot.png')
    return fig


#  Create a draw_box_plot function that uses Seaborn to draw two adjacent box plots similar to "examples/Figure_3.png".
#  These box plots should show how the values are distributed within a given year or month and how it compares over time. 
# The title of the first chart should be Year-wise Box Plot (Trend) and 
# the title of the second chart should be Month-wise Box Plot (Seasonality). 
# Make sure the month labels on bottom start at Jan and the x and y axis are labeled correctly. 
# The boilerplate includes commands to prepare the data.

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)
    fig = plt.figure(figsize=(16, 6))

    plt.subplot(1,2,1)
    sns.boxplot(x='year',y='value',data=df_box)
    plt.title('Year-wise Box Plot (Trend)')
    plt.xlabel('Year')
    plt.ylabel('Page Views')

    plt.subplot(1,2,2)
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    sns.boxplot(x='month',y='value',data=df_box,order=month_order)
    plt.title('Month-wise Box Plot (Seasonality)')
    plt.xlabel('Month')
    plt.ylabel('Page Views')

    # Save image and return fig (don't change this part)
    fig.savefig('box_plot.png')
    return fig
