import pandas as pd

# File path
file_path = r"C:\Users\ZIZIPHO\Desktop\DataScienceLab\Part 3\Migration stock\unfiltered_ims_stock_by_sex_destination_and_origin.xlsx"

# Read Table 1
df = pd.read_excel(file_path, sheet_name="Table 1", skiprows=10)

# Clean column names
df.columns = df.columns.str.strip()

# Strip spaces in name columns
df['Region, development group, country or area of origin'] = df['Region, development group, country or area of origin'].astype(str).str.strip()
df['Region, development group, country or area of destination'] = df['Region, development group, country or area of destination'].astype(str).str.strip()

# Automatically find codes for Nigeria and UK
nigeria_code = df.loc[df['Region, development group, country or area of origin'].str.contains('Nigeria', case=False, na=False), 'Location code of origin'].unique()[0]
uk_code = df.loc[df['Region, development group, country or area of destination'].str.contains('United Kingdom', case=False, na=False), 'Location code of destination'].unique()[0]

print("Nigeria code:", nigeria_code)
print("UK code:", uk_code)

# Filter row(s) for Nigeria as origin and UK as destination
nigeria_to_uk_rows = df[(df['Location code of origin'] == nigeria_code) & (df['Location code of destination'] == uk_code)]

# Identify all year columns from 2000 to 2026
year_cols = [col for col in df.columns if isinstance(col, str) and any(col.startswith(str(year)) for year in range(2000, 2027))]

# Sum all rows to get total migrants per year
total_migration = nigeria_to_uk_rows[year_cols].sum(axis=0)

# Create a clean DataFrame
clean_df = pd.DataFrame({
    'Year': total_migration.index,
    'Number of Migrants': total_migration.values
})

# Save clean CSV
output_path = r"C:\Users\ZIZIPHO\Desktop\DataScienceLab\Part 3\Migration stock\nigeria_to_uk_total_migration_2000_2026.csv"
clean_df.to_csv(output_path, index=False)

print("Clean total migration CSV saved at:", output_path)
print(clean_df) 