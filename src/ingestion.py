"""Ingest a DLD-shaped, synthetic CSV export; no live DLD connection."""
from pathlib import Path
import pandas as pd
REQUIRED = {'transaction_id','transaction_date','area','property_type','price_aed','area_sqm'}
def load_transactions(path):
    path=Path(path)
    if not path.is_file(): raise FileNotFoundError(path)
    if path.suffix.lower()=='.csv': df=pd.read_csv(path)
    elif path.suffix.lower()=='.xlsx': df=pd.read_excel(path)
    else: raise ValueError('Supported formats: CSV or XLSX')
    missing=REQUIRED-set(df.columns)
    if missing: raise ValueError(f'Missing columns: {sorted(missing)}')
    return df
