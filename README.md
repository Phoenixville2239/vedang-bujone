# Customer Churn Prediction & Retention Analytics

A baseline machine-learning workflow to explore customer attributes and classify churn in a demonstration dataset.

**Data note:** The CSV contains synthetic customer records generated for learning. It is not real customer data.

## Run
```bash
pip install -r requirements.txt
python src/train_model.py
```

The script preprocesses numerical and categorical features, trains logistic regression, prints classification metrics and saves the fitted pipeline in `outputs/`.

## Limitations
This is a learning baseline. Performance on synthetic data does not demonstrate real-world predictive accuracy. Validate on representative, permitted data before any business use.
