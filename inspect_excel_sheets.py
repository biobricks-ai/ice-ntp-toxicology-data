import pandas as pd

try:
    xl = pd.ExcelFile("download/acute_oral.xlsx")
    print(xl.sheet_names)
    
    # Read the 'Data' sheet if it exists, otherwise inspect headers
    if 'Data' in xl.sheet_names:
        df = pd.read_excel("download/acute_oral.xlsx", sheet_name='Data')
        print("Sheet: Data")
        print(df.columns)
        print(df.head(2))
    else:
        for sheet in xl.sheet_names:
            print(f"Sheet: {sheet}")
            df = pd.read_excel("download/acute_oral.xlsx", sheet_name=sheet)
            print(df.head(5))
except Exception as e:
    print(e)
