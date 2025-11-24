import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine

db_path = 'db.sqlite3'
engine = create_engine(f'sqlite:///{db_path}', echo=False)
table_name = 'nepse_history'

data_source = Path(r'C:\Stock_Prediction\Stock-Prediction-Backend\nepse_data.xlsx')

def process_excel_file(excel_file):
    print(f"\nProcessing file: {excel_file.name}")
    try:
        xls = pd.ExcelFile(excel_file, engine='openpyxl')
    except Exception as e:
        print(f"Error reading {excel_file.name}: {e}")
        return

    for sheet_name in xls.sheet_names:
        df = pd.read_excel(xls, sheet_name=sheet_name)
        if df.empty:
            continue

        # Clean column names
        df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

        # Add date column if missing
        if 'date' not in df.columns:
            try:
                df['date'] = pd.to_datetime(sheet_name)
            except:
                df['date'] = sheet_name  # keep as string if conversion fails

        # Remove duplicates if needed
        if 'symbol' in df.columns and 'date' in df.columns:
            df = df.drop_duplicates(subset=['date', 'symbol'])

        # Append to DB
        df.to_sql(table_name, con=engine, if_exists='append', index=False)


if data_source.is_file():
    process_excel_file(data_source)
elif data_source.is_dir():
    excel_files = list(data_source.glob('*.xlsx'))
    if not excel_files:
        print("No Excel files found in the folder.")
    for excel_file in excel_files:
        process_excel_file(excel_file)
else:
    print("Invalid path. Please provide a valid file or folder.")

# print("\nAll files processed successfully!")
