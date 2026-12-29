# Dubai Real Estate Market Intelligence | Python ETL & Analytics

A public, **synthetic-data demonstration** of an ETL and analytics workflow inspired by a Dubai real estate market intelligence project. It shows how transaction exports can be validated, transformed and summarized for downstream Power BI or Tableau reporting.

**Project status:** Runnable portfolio prototype. The included data is fictional and **not** Dubai Land Department (DLD) data. This repository does **not** connect to a live DLD API, scrape a government website, automatically load a database, or implement forecasting. Those are possible future extensions and should not be represented as deployed features.

## Architecture
CSV/XLSX export -> schema checks -> type conversion & quality filters -> deduplication -> price-per-sqm metric -> area/monthly KPI tables -> CSV exports for BI.

## Project files
- `src/ingestion.py`: validate and load transactions.
- `src/transformation.py`: clean dates, numeric values, duplicates and derive price per square metre.
- `src/analytics.py`: area/property-type and monthly transaction KPIs.
- `src/reporting.py`: export BI-ready CSV tables.
- `main.py`: run the pipeline.
- `sample_data/`: synthetic transactions only.
- `tests/`: basic unit test.

## Run locally
```bash
python -m venv .venv
# Activate the environment for your OS
pip install -r requirements.txt
python main.py --input sample_data/synthetic_transactions.csv --output outputs
python -m unittest discover -s tests
```

## Outputs
- `clean_transactions.csv`
- `area_summary.csv`
- `monthly_summary.csv`

## Data model
Required fields: `transaction_id`, `transaction_date`, `area`, `property_type`, `price_aed`, `area_sqm`. This is a simplified demonstration schema, **not** a claim about the official DLD export schema. Adapt column mappings for an authorized source before using real data.

## Future enhancements (not implemented)
- Authorized DLD data connector and scheduled ingestion
- SQL Server or Snowflake persistence
- Power BI dashboards and documented KPI definitions
- Predictive models with train/test evaluation and uncertainty estimates

## Responsible use
Only publish data you are authorized to share. Never commit API keys, customer details, confidential exports or credentials. No official DLD affiliation is implied.
