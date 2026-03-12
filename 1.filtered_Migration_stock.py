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

# Filter row for Nigeria as origin
nigeria_row = df[df['Location code of origin'] == nigeria_code]

# Identify all year columns 2000–2026
year_cols = [col for col in df.columns if isinstance(col, str) and any(col.startswith(str(year)) for year in range(2000, 2027, 1))]

# Extract migration counts for UK
# If UK data is under numeric code columns, check for uk_code as string
uk_col_candidates = [c for c in df.columns if str(uk_code) in str(c)]
if uk_col_candidates:
    uk_col = uk_col_candidates[0]
    nigeria_to_uk = nigeria_row[year_cols + [uk_col]]  # keep year columns + UK column
else:
    nigeria_to_uk = nigeria_row[year_cols]  # fallback: all year columns

# Save to CSV
output_path = r"C:\Users\ZIZIPHO\Desktop\DataScienceLab\Part 3\Migration stock\nigeria_to_uk_migration_2000_2026.csv"
nigeria_to_uk.to_csv(output_path, index=False)

print("Filtered Nigeria → UK migration (2000–2026) saved at:", output_path)
print(nigeria_to_uk)

