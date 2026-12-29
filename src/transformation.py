"""Normalize, validate and deduplicate transaction records."""
import pandas as pd

def clean_transactions(df):
    out=df.copy()
    out['transaction_date']=pd.to_datetime(out['transaction_date'],errors='coerce')
    for col in ['price_aed','area_sqm']:
        out[col]=pd.to_numeric(out[col],errors='coerce')
    for col in ['area','property_type']:
        out[col]=out[col].astype('string').str.strip()
    out=out.dropna(subset=['transaction_id','transaction_date','area','property_type','price_aed','area_sqm'])
    out=out[(out.price_aed>0)&(out.area_sqm>0)&(out.area!='')&(out.property_type!='')]
    out=out.drop_duplicates(subset=['transaction_id'],keep='last').copy()
    out['price_per_sqm']=out.price_aed/out.area_sqm
    out['year_month']=out.transaction_date.dt.strftime('%Y-%m')
    return out
