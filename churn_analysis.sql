-- Import sample_customer_churn.csv into a table named customers.
SELECT ROUND(100.0 * SUM(CASE WHEN churn=1 THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_pct
FROM customers;

SELECT contract_type, COUNT(*) AS customers,
       SUM(CASE WHEN churn=1 THEN 1 ELSE 0 END) AS churned_customers
FROM customers GROUP BY contract_type ORDER BY churned_customers DESC;

SELECT tech_support, COUNT(*) AS customers, AVG(churn * 1.0) AS churn_rate
FROM customers GROUP BY tech_support;
