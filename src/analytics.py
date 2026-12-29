"""Descriptive market KPIs. No predictive model is claimed."""

def area_summary(df):
    summary=df.groupby(['area','property_type'],as_index=False).agg(
      transactions=('transaction_id','count'),
      total_value_aed=('price_aed','sum'),
      median_price_aed=('price_aed','median'),
      median_price_per_sqm=('price_per_sqm','median'))
    return summary.sort_values(['transactions','area'],ascending=[False,True])

def monthly_summary(df):
    return df.groupby('year_month',as_index=False).agg(
      transactions=('transaction_id','count'),
      total_value_aed=('price_aed','sum'),
      median_price_per_sqm=('price_per_sqm','median'))
