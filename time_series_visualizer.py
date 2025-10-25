import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')
df = df[(df['value'] >= df['value'].quantile(0.025)) & (df['value'] <= df['value'].quantile(0.975))]

def draw_line_plot():
    fig, ax = plt.subplots(figsize=(10,6))
    ax.plot(df.index, df['value'], color='red')
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    df2 = df.copy()
    df2['year'] = df2.index.year
    df2['month'] = df2.index.month_name()
    df3 = df2.groupby(['year','month'])['value'].mean().unstack()
    month_order = ['January','February','March','April','May','June','July','August','September','October','November','December']
    df3 = df3[month_order]
    fig = df3.plot(kind='bar', figsize=(10,6)).figure
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(title='Months')
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    df4 = df.copy().reset_index()
    df4['year'] = df4['date'].dt.year
    df4['month'] = df4['date'].dt.strftime('%b')
    month_order = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15,6))
    sns.boxplot(x='year', y='value', data=df4, ax=ax1)
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')
    sns.boxplot(x='month', y='value', data=df4, order=month_order, ax=ax2)
    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')
    fig.savefig('box_plot.png')
    return fig

if __name__ == '__main__':
    draw_line_plot()
    draw_bar_plot()
    draw_box_plot()
