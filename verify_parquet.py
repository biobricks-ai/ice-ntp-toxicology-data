import pandas as pd
import pyarrow.parquet as pq

try:
    df = pd.read_parquet("brick/data.parquet")
    print(f"Read {len(df)} rows")
    print(df.head())
except Exception as e:
    print(e)
