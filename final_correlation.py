import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Remittances Data

remittances_data = {
    "Year": [
        2000,2001,2002,2003,2004,2005,2006,2007,2008,2009,
        2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,
        2020,2021,2022,2023,2024
    ],
    "Remittances": [
        1.052142e+06,5.933584e+05,9.039780e+05,1.156224e+07,2.085560e+07,
        6.803027e+07,1.015608e+08,5.400630e+07,5.814876e+07,4.703579e+07,
        4.747469e+07,7.550616e+07,3.870239e+07,5.048264e+07,5.461572e+07,
        1.035451e+09,7.447711e+08,2.753458e+08,6.767628e+07,9.060008e+07,
        9.210166e+07,8.254529e+07,8.242428e+07,8.409685e+07,9.230130e+07
    ]
}

remittances_df = pd.DataFrame(remittances_data)

print("\nNigeria Remittances:")
print(remittances_df)

# Migration Data

migration_data = {
    "Year": [2000, 2005, 2010, 2015, 2020, 2024],
    "Number of Migrants": [83822, 125003, 189847, 236603, 286251, 324007]
}

migration_df = pd.DataFrame(migration_data)

print("\nClean Migration Data:")
print(migration_df)

# Merge Datasets

merged_df = pd.merge(migration_df, remittances_df, on="Year", how="inner")

print("\nMerged Dataset:")
print(merged_df)

# Correlation Calculation

correlation = merged_df["Number of Migrants"].corr(merged_df["Remittances"])

print("\nCorrelation between migrants and remittances:")
print(correlation)

print("\nCorrelation Matrix:")
print(merged_df[["Number of Migrants", "Remittances"]].corr())

# Create Subplots (All Graphs in One Window)

fig, axs = plt.subplots(3, figsize=(10, 12))

# 1 Remittances over time
axs[0].plot(remittances_df["Year"], remittances_df["Remittances"], marker='o')
axs[0].set_title("Nigeria Remittances Over Time")
axs[0].set_xlabel("Year")
axs[0].set_ylabel("Remittances")
axs[0].grid(True)

# 2 Migration over time
axs[1].plot(migration_df["Year"], migration_df["Number of Migrants"], marker='o')
axs[1].set_title("Number of Nigerian Migrants Over Time")
axs[1].set_xlabel("Year")
axs[1].set_ylabel("Number of Migrants")
axs[1].grid(True)

# 3 Migrants vs Remittances Scatter Plot + Trend Line
axs[2].scatter(merged_df["Number of Migrants"], merged_df["Remittances"])

# Regression line
z = np.polyfit(merged_df["Number of Migrants"], merged_df["Remittances"], 1)
p = np.poly1d(z)
axs[2].plot(merged_df["Number of Migrants"], p(merged_df["Number of Migrants"]))

axs[2].set_title("Migrants vs Remittances")
axs[2].set_xlabel("Number of Migrants")
axs[2].set_ylabel("Remittances")
axs[2].grid(True)

plt.tight_layout()
plt.show()