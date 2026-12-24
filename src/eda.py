import pandas as pd                          # load pandas to work with tables

df = pd.read_csv("data/world_clean.csv")     # read the cleaned data

# # number of (rows, columns)
# print(df.shape)  

# #gives datatypes of each col
# print(df.dtypes)     

# # % of missing values per column
# print(df.isnull().mean().mul(100).round(1))  

# # first and last year
# print(df["year"].min(), df["year"].max())   

# # number of different countries
# print(df["country"].nunique())           

# count, mean, spread, min, quartiles, max
# print(df["gdp_growth"].describe())    

# # columns we want to see
# cols = ["country", "year", "gdp_growth"]  

#  # 5 highest growth rows
# print(df.nlargest(5, "gdp_growth")[cols])  

# # 5 lowest growth rows
# print(df.nsmallest(5, "gdp_growth")[cols])   

import os                                    # to create folders
import matplotlib.pyplot as plt              # to draw and save plots
import seaborn as sns                        # for the correlation heatmap

os.makedirs("assets", exist_ok=True)         # create assets folder if missing
num = df.select_dtypes("number").drop(columns="year")   # numeric columns, without year

# 1. Missing values
plt.figure(figsize=(10, 6))                  # new blank figure (width, height)
df.isnull().mean().mul(100).sort_values().plot(kind="barh")   # % missing as bars
plt.title("Missing values (%)")              # heading
plt.tight_layout()                           # stop labels getting cut off
plt.savefig("assets/missing_values.png")     # save as image
plt.close()                                  # close the figure

# 2. Distributions
num.hist(figsize=(14, 10), bins=30)          # one histogram per column, 30 bars each
plt.tight_layout()
plt.savefig("assets/distributions.png")
plt.close()

# 3. Correlations
plt.figure(figsize=(12, 9))
sns.heatmap(num.corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
plt.title("Correlation between columns")
plt.tight_layout()
plt.savefig("assets/correlation.png")
plt.close()
