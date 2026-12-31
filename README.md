# AI-Powered Job Market Intelligence Dashboard

Explore job-posting patterns, salary ranges, locations and skill mentions.

**Data note:** `data/sample_job_postings.csv` is synthetic demonstration data generated for this portfolio. It is not scraped from live job boards and cannot support claims about actual market demand.

## Run
```bash
pip install -r requirements.txt
python src/analyze_jobs.py
```

The script validates and cleans the data, then exports role, location and skill summaries to `outputs/`.

## Power BI
Import the sample CSV and the generated output CSVs into Power BI Desktop. Suggested visuals: postings by role, average salary by role, postings by location, skill frequency, and slicers for location/employment type.

## SQL
See `sql/job_market_analysis.sql`. Import the CSV into a SQL table named `job_postings` before running the queries.
