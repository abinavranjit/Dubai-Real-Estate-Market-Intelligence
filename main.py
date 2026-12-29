"""Run a synthetic Dubai property transaction analytics demo."""
import argparse
from src.ingestion import load_transactions
from src.transformation import clean_transactions
from src.analytics import area_summary,monthly_summary
from src.reporting import export_outputs

def run(source,output):
    df=clean_transactions(load_transactions(source))
    if df.empty: raise ValueError('No valid transactions after cleaning')
    return export_outputs(df,area_summary(df),monthly_summary(df),output)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--input',default='sample_data/synthetic_transactions.csv')
    p.add_argument('--output',default='outputs')
    args=p.parse_args()
    print('Reports saved to:',run(args.input,args.output))
