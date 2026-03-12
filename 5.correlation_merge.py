import pandas as pd
import matplotlib.pyplot as plt

# FILE PATHS

remittance_file = r"C:\Users\ZIZIPHO\Desktop\DataScienceLab\Part 3\Remittances\API_BM.TRF.PWKR.CD.DT_DS2_en_excel_v2_838.xls"

migration_file = r"C:\Users\ZIZIPHO\Desktop\DataScienceLab\Part 3\Migration stock\new_nigeria_to_uk_total_migration_2000_2026.csv"

output_file = r"C:\Users\ZIZIPHO\Desktop\DataScienceLab\Part 3\merged_migration_remittances.csv"


# LOAD REMITTANCES DATA

remit_df = pd.read_excel(remittance_file, skiprows=3)

# Extract Nigeria
nigeria_remit = remit_df[remit_df["Country Name"] == "Nigeria"]

# Select years
year_cols = [str(year) for year in range(2000, 2025)]
nigeria_remit = nigeria_remit[year_cols]

# Convert to Year | Remittances format
nigeria_remit = nigeria_remit.T.reset_index()
nigeria_remit.columns = ["Year", "Remittances"]

nigeria_remit["Year"] = nigeria_remit["Year"].astype(int)

print("\nNigeria Remittances:")
print(nigeria_remit)


# -----------------------------
# LOAD MIGRATION DATA
# -----------------------------

migration_df = pd.read_csv(migration_file)

migration_df["Year"] = migration_df["Year"].astype(int)

# FIX: Sum male + female migrants
migration_df = migration_df.groupby("Year", as_index=False)["Number of Migrants"].sum()

print("\nClean Migration Data:")
print(migration_df)


# MERGE DATASETS


merged_df = pd.merge(migration_df, nigeria_remit, on="Year", how="inner")

print("\nMerged Dataset:")
print(merged_df)


# CORRELATION

correlation = merged_df["Number of Migrants"].corr(merged_df["Remittances"])

print("\nCorrelation between migrants and remittances:")
print(correlation)


# SAVE MERGED DATA

merged_df.to_csv(output_file, index=False)

print("\nMerged dataset saved to:")
print(output_file)


# VISUALIZATION 1
# Migration vs Remittances trend

plt.figure()

plt.plot(merged_df["Year"], merged_df["Number of Migrants"], marker='o', label="Migrants to UK")
plt.plot(merged_df["Year"], merged_df["Remittances"], marker='o', label="Remittances to Nigeria")

plt.title("Nigeria Migration to UK vs Remittances (2000–2024)")
plt.xlabel("Year")
plt.ylabel("Value")
plt.legend()

plt.show()


# -----------------------------
# VISUALIZATION 2
# Correlation scatter plot
# -----------------------------

plt.figure()

plt.scatter(merged_df["Number of Migrants"], merged_df["Remittances"])

plt.title("Correlation: Migration vs Remittances")
plt.xlabel("Number of Migrants to UK")
plt.ylabel("Remittances to Nigeria")

plt.show()