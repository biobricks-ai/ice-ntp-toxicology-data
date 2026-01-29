import pandas as pd

try:
    df = pd.read_excel("download/acute_oral.xlsx")
    print(df.head())
    print(df.columns)
except Exception as e:
    print(e)
