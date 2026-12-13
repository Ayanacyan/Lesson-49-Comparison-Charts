import pandas as pd 
import matplotlib.pyplot as plt

df=pd.read_csv("FuelConsumption.csv")
avg_co2=df.groupby("MAKE")["CO2EMISSIONS"].mean()
avg_co2.plot(kind="bar", title="Average CO2 emissions by Make")
plt.xlabel("Make")
plt.ylabel("Average CO2 Emissions")
plt.show()

country_count=df["MAKE"].value_counts()
country_count.plot(kind="bar", title="# of Vehicle Records by Make")
plt.xlabel("make")
plt.ylabel("# of Vehicle Records")
plt.show()

avg_co2.sort_values().plot(kind="line", marker="o", title="CO2 emissions by Make")
plt.xlabel("make")
plt.ylabel("Average CO2 emmisions")
plt.grid()
plt.show()

df["co2_category"] = pd.cut( df["CO2EMISSIONS"], bins=[0, 200, 250, 300, 350, 600], labels=["very low", "low", "moderate", "high", "very high"],)
category_data=pd.crosstab(df["MAKE"], df["co2_category"])
category_data.plot(kind="bar", stacked=True, title="Co2 emissions by Make")
plt.xlabel("Make")
plt.ylabel("# of Vehicles")
plt.legend(title="CO2 Emissions")
plt.show()                        
