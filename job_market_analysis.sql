-- Import sample_job_postings.csv into a table named job_postings.
SELECT job_title, COUNT(*) AS posting_count
FROM job_postings GROUP BY job_title ORDER BY posting_count DESC;

SELECT job_title, ROUND(AVG(salary_lpa), 2) AS avg_salary_lpa
FROM job_postings WHERE salary_lpa IS NOT NULL
GROUP BY job_title ORDER BY avg_salary_lpa DESC;

SELECT location, COUNT(*) AS posting_count
FROM job_postings GROUP BY location ORDER BY posting_count DESC;

SELECT min_experience_years, COUNT(*) AS posting_count
FROM job_postings GROUP BY min_experience_years ORDER BY min_experience_years;
