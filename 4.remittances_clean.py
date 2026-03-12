import pandas as pd

# File path
file_path = r"C:\Users\ZIZIPHO\Desktop\DataScienceLab\Part 3\Remittances\API_BM.TRF.PWKR.CD.DT_DS2_en_excel_v2_838.xls"

# Read Excel (skip metadata rows)
df = pd.read_excel(file_path, sheet_name=0, skiprows=3)

# Check columns
print("Columns in dataset:")
print(df.columns)

# The country name column (column 4)
country_col = df.columns[0]   # usually "Country Name"

# Filter for Nigeria
nigeria_df = df[df[country_col].str.contains("Nigeria", case=False, na=False)]

# Extract year columns from 2000 to 2024
year_cols = [col for col in df.columns if str(col).isdigit() and 2000 <= int(col) <= 2024]

# Keep only Nigeria and the selected years
result = nigeria_df[[country_col] + year_cols]

# Save cleaned CSV
output_path = r"C:\Users\ZIZIPHO\Desktop\DataScienceLab\Part 3\Remittances\nigeria_remittances_2000_2024.csv"
result.to_csv(output_path, index=False)

print("Nigeria remittances extracted successfully.")
print("Saved to:", output_path)

# Preview
print(result)