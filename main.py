import pandas as pd 
import matplotlib.pyplot as plt

df=pd.read_csv("life.csv")
avg_life=df.groupby("continent")["life_exp"].mean()
avg_life.plot(kind="bar", title="Average Life Expectancy by Continent")
plt.xlabel("continent")
plt.ylabel("Average life Expectancy")
plt.show()

country_count=df["continent"].value_counts()
country_count.plot(kind="bar", title="Number of Countries by Continent")
plt.xlabel("continent")
plt.ylabel("# of Countries")
plt.show()

avg_life.sort_values().plot(kind="line", marker="o", title="Life Expectancy across Continents")
plt.xlabel("continent")
plt.ylabel("Average life Expectancy")
plt.grid()
plt.show()

df["life_category"]=pd.cut(df["life_exp"],bins=[0, 60, 75, 100], labels=["low", "medium", "high"])
category_data=pd.crosstab(df["continent"], df["life_category"])
category_data.plot(kind="bar", stacked=True, title="Life Expectancy by Continent")
plt.xlabel("continent")
plt.ylabel("# of Countries")
plt.legend(title="Life Expectancy")
plt.show()