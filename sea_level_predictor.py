import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress




def main():
    df = pd.read_csv('epa-sea-level.csv')
    draw_plot(df)
    print(df.head())



def draw_plot(df):
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])
    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    plt.plot(df['Year'], slope * df['Year'] + intercept, color='red')
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.savefig('sea_level_plot.png')
    return plt.gca()




if __name__ == "__main__":
    main()