"""Export clean data and KPI tables for Power BI / Tableau."""
from pathlib import Path

def export_outputs(clean, areas, monthly, output_dir):
    path=Path(output_dir)
    path.mkdir(parents=True,exist_ok=True)
    clean.to_csv(path/'clean_transactions.csv',index=False)
    areas.to_csv(path/'area_summary.csv',index=False)
    monthly.to_csv(path/'monthly_summary.csv',index=False)
    return path
