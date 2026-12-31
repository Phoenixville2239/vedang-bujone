from pathlib import Path
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "sample_customer_churn.csv")
X, y = df.drop(columns=["customer_id", "churn"]), df["churn"]
numeric = X.select_dtypes(include="number").columns.tolist()
categorical = X.select_dtypes(exclude="number").columns.tolist()

num_pipe = Pipeline([("imputer", SimpleImputer(strategy="median")),
                     ("scaler", StandardScaler())])
cat_pipe = Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                     ("onehot", OneHotEncoder(handle_unknown="ignore"))])
prep = ColumnTransformer([("numeric", num_pipe, numeric),
                          ("categorical", cat_pipe, categorical)])
model = Pipeline([("preprocess", prep),
                  ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced"))])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=.25, random_state=42, stratify=y
)
model.fit(X_train, y_train)
pred, scores = model.predict(X_test), model.predict_proba(X_test)[:,1]
print("Classification report:\n", classification_report(y_test, pred, zero_division=0))
print("Confusion matrix:\n", confusion_matrix(y_test, pred))
print("ROC-AUC:", round(roc_auc_score(y_test, scores), 3))

out = ROOT / "outputs"
out.mkdir(exist_ok=True)
joblib.dump(model, out / "churn_pipeline.joblib")
print("Saved model:", out / "churn_pipeline.joblib")
