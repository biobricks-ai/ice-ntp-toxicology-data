import pandas as pd
import glob
import os
import pyarrow as pa
import pyarrow.parquet as pq

def process_file(filepath):
    print(f"Processing {filepath}")
    dfs = []
    try:
        xl = pd.ExcelFile(filepath)
        sheet_names = xl.sheet_names
        
        # Determine which sheets to read
        data_sheets = []
        if 'Data' in sheet_names:
            data_sheets.append('Data')
        else:
            # Look for sheets starting with Data_
            for sheet in sheet_names:
                if sheet.startswith('Data'):
                    data_sheets.append(sheet)
        
        if not data_sheets:
            print(f"Warning: No data sheets found in {filepath}. Sheets: {sheet_names}")
            return None
            
        for sheet in data_sheets:
            print(f"  Reading sheet: {sheet}")
            df = pd.read_excel(filepath, sheet_name=sheet)
            # Add source info
            df['source_file'] = os.path.basename(filepath)
            df['source_sheet'] = sheet
            dfs.append(df)
            
        if dfs:
            # Concatenate sheets from the same file
            file_df = pd.concat(dfs, ignore_index=True)
            return file_df
        return None
        
    except Exception as e:
        print(f"Error processing {filepath}: {e}")
        return None

def main():
    files = glob.glob("download/*.xlsx")
    all_data = []
    
    for filepath in files:
        df = process_file(filepath)
        if df is not None:
            all_data.append(df)
            
    if not all_data:
        print("No data processed!")
        exit(1)
        
    full_df = pd.concat(all_data, ignore_index=True)
    
    # Normalize column names
    full_df.columns = [str(c).lower().replace(" ", "_") for c in full_df.columns]
    
    # Rename smile to smiles if needed (it seems it is SMILES in the file)
    if 'smiles' in full_df.columns:
        # Standardize smiles column
        full_df = full_df.dropna(subset=['smiles'])
    else:
        print("Warning: No SMILES column found!")
        
    # Ensure types for parquet
    for col in full_df.columns:
        if full_df[col].dtype == 'object':
            full_df[col] = full_df[col].astype(str)
            
    os.makedirs("brick", exist_ok=True)
    output_path = "brick/data.parquet"
    
    table = pa.Table.from_pandas(full_df)
    pq.write_table(table, output_path)
    print(f"Written {len(full_df)} records to {output_path}")

if __name__ == "__main__":
    main()
