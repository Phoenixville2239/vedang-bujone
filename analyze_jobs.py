from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "sample_job_postings.csv")
required = {"job_id", "job_title", "location", "salary_lpa", "skills"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing columns: {sorted(missing)}")

df = df.drop_duplicates("job_id").dropna(subset=["job_title", "location"])
df["salary_lpa"] = pd.to_numeric(df["salary_lpa"], errors="coerce")
out = ROOT / "outputs"
out.mkdir(exist_ok=True)

roles = df.groupby("job_title").agg(
    postings=("job_id", "count"), average_salary_lpa=("salary_lpa", "mean")
).round(2).sort_values("postings", ascending=False)
locations = df.groupby("location").size().rename("postings").sort_values(ascending=False)
skill_counts = (df["skills"].fillna("").str.split(",").explode().str.strip()
                .loc[lambda s: s.ne("")].value_counts()
                .rename_axis("skill").reset_index(name="mentions"))

roles.to_csv(out / "role_summary.csv")
locations.to_csv(out / "location_summary.csv")
skill_counts.to_csv(out / "skill_frequency.csv", index=False)
print("Rows analysed:", len(df))
print("\nRole summary:\n", roles)
print("\nLocation summary:\n", locations)
print("\nTop skills:\n", skill_counts.head(10).to_string(index=False))
print("\nSaved summaries in", out)
