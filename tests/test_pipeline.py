import unittest
import pandas as pd
from src.transformation import clean_transactions
from src.analytics import area_summary
class PipelineTests(unittest.TestCase):
    def test_invalid_and_duplicate_rows(self):
        df=pd.DataFrame([{'transaction_id':'A','transaction_date':'2025-01-01','area':'Demo','property_type':'Apartment','price_aed':100,'area_sqm':10}, {'transaction_id':'A','transaction_date':'2025-01-01','area':'Demo','property_type':'Apartment','price_aed':200,'area_sqm':10}, {'transaction_id':'B','transaction_date':'2025-01-01','area':'Demo','property_type':'Apartment','price_aed':-1,'area_sqm':10}])
        clean=clean_transactions(df)
        self.assertEqual(len(clean),1)
        self.assertEqual(clean.iloc[0]['price_per_sqm'],20)
        self.assertEqual(area_summary(clean).iloc[0]['transactions'],1)
if __name__=='__main__': unittest.main()
