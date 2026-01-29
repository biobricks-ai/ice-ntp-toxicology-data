import pandas as pd
import glob

files = [
    "download/skin_sensitization.xlsx",
    "download/skin_irritation.xlsx",
    "download/endocrine.xlsx"
]

for f in files:
    try:
        xl = pd.ExcelFile(f)
        print(f"{f} sheets: {xl.sheet_names}")
    except Exception as e:
        print(f"Error reading {f}: {e}")
