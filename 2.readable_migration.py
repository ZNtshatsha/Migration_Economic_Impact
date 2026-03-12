import pandas as pd

# Load your filtered CSV
df = pd.read_csv(r"C:\Users\ZIZIPHO\Desktop\DataScienceLab\Part 3\Migration stock\nigeria_to_uk_migration_2000_2026.csv")

# Sum across all rows to get total migration per year
total_migration = df.sum(axis=0)

# make a clean table
clean_df = pd.DataFrame({
    'Year': total_migration.index,
    'Number of Migrants': total_migration.values
})

clean_df.to_csv(r"C:\Users\ZIZIPHO\Desktop\DataScienceLab\Part 3\Migration stock\nigeria_to_uk_migration_totals_2000_2026.csv", index=False)

print(clean_df)