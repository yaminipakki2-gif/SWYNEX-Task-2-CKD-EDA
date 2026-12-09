"""
SWYNEX Task 2: Exploratory Data Analysis of the CKD dataset.
Keep ckd_cleaned.csv in this project folder before running.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
DATA = HERE / "ckd_cleaned.csv"
OUT = HERE / "outputs"
OUT.mkdir(exist_ok=True)

if not DATA.exists():
    raise FileNotFoundError("Put Task 1's ckd_cleaned.csv beside this script, then run again.")

df = pd.read_csv(DATA)
df.columns = df.columns.str.strip().str.lower()
df = df.replace(r"^\s*$", pd.NA, regex=True)

numeric = ["age","bp","sg","al","su","bgr","bu","sc","sod","pot","hemo","pcv","wbcc","rbcc"]
categorical = ["rbc","pc","pcc","ba","htn","dm","cad","appet","pe","ane","class"]
for col in numeric:
    df[col] = pd.to_numeric(df[col], errors="coerce")
for col in categorical:
    df[col] = df[col].astype("string").str.strip().str.lower()

print("Dataset shape:", df.shape)
print("Exact duplicate rows:", df.duplicated().sum())

# Column profile and missing values
profile = pd.DataFrame({
    "dtype": df.dtypes.astype(str),
    "non_missing": df.notna().sum(),
    "missing": df.isna().sum(),
    "missing_percent": (df.isna().mean() * 100).round(2)
})
profile.to_csv(OUT / "column_profile.csv", index_label="column")
profile[["missing", "missing_percent"]].sort_values(
    "missing", ascending=False
).to_csv(OUT / "missing_value_summary.csv", index_label="column")

# Descriptive statistics
stats = df[numeric].describe().T
stats["median"] = df[numeric].median()
stats["missing"] = df[numeric].isna().sum()
stats.round(2).to_csv(OUT / "descriptive_statistics.csv")

# Class distribution
class_counts = df["class"].value_counts(dropna=False).rename_axis("class").reset_index(name="count")
class_counts["percent"] = (class_counts["count"] / len(df) * 100).round(2)
class_counts.to_csv(OUT / "class_distribution.csv", index=False)

# Numeric comparisons between class labels
df.groupby("class")[numeric].agg(["count", "mean", "median"]).round(2).to_csv(
    OUT / "numeric_summary_by_class.csv"
)

# Categorical cross-tabs
for col in categorical[:-1]:
    pd.crosstab(df[col].fillna("missing"), df["class"], margins=True).to_csv(
        OUT / f"{col}_by_class.csv"
    )

# Charts
plt.figure(figsize=(7,5))
df["class"].value_counts().reindex(["ckd","notckd"]).plot(kind="bar")
plt.title("CKD Class Distribution")
plt.xlabel("Class"); plt.ylabel("Number of records")
plt.xticks(rotation=0); plt.tight_layout()
plt.savefig(OUT / "01_class_distribution.png", dpi=160); plt.close()

plt.figure(figsize=(9,6))
profile["missing"].sort_values().plot(kind="barh")
plt.title("Missing Values by Attribute")
plt.xlabel("Missing records"); plt.ylabel("Attribute")
plt.tight_layout(); plt.savefig(OUT / "02_missing_values.png", dpi=160); plt.close()

for col, title, filename in [
    ("sc","Serum Creatinine by Class","03_creatinine_by_class.png"),
    ("hemo","Hemoglobin by Class","04_hemoglobin_by_class.png"),
    ("bu","Blood Urea by Class","05_blood_urea_by_class.png")
]:
    values = [df.loc[df["class"] == c, col].dropna() for c in ["ckd","notckd"]]
    plt.figure(figsize=(7,5))
    plt.boxplot(values, tick_labels=["CKD", "Not CKD"], showfliers=True)
    plt.title(title); plt.xlabel("Class"); plt.ylabel(col.upper())
    plt.tight_layout(); plt.savefig(OUT / filename, dpi=160); plt.close()

corr = df[numeric].corr()
corr.round(3).to_csv(OUT / "numeric_correlation_matrix.csv")
fig, ax = plt.subplots(figsize=(10,8))
im = ax.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
ax.set_xticks(range(len(numeric)), numeric, rotation=45, ha="right")
ax.set_yticks(range(len(numeric)), numeric)
ax.set_title("Correlation Matrix")
fig.colorbar(im, ax=ax, label="Correlation")
fig.tight_layout(); fig.savefig(OUT / "06_correlation_heatmap.png", dpi=160); plt.close(fig)

# Evidence-based insight text generated from the input file
def mean_for(col, group):
    return df.loc[df["class"] == group, col].mean()

ckd_n = int((df["class"] == "ckd").sum())
notckd_n = int((df["class"] == "notckd").sum())
htn_yes = int(((df["class"] == "ckd") & (df["htn"] == "yes")).sum())
dm_yes = int(((df["class"] == "ckd") & (df["dm"] == "yes")).sum())
insights = [
    f"1. {len(df)} records: {ckd_n} CKD ({ckd_n/len(df)*100:.1f}%) and {notckd_n} not-CKD ({notckd_n/len(df)*100:.1f}%).",
    f"2. Mean serum creatinine: CKD {mean_for('sc','ckd'):.2f}; not-CKD {mean_for('sc','notckd'):.2f}.",
    f"3. Mean blood urea: CKD {mean_for('bu','ckd'):.2f}; not-CKD {mean_for('bu','notckd'):.2f}.",
    f"4. Mean hemoglobin: CKD {mean_for('hemo','ckd'):.2f}; not-CKD {mean_for('hemo','notckd'):.2f}.",
    f"5. Mean random blood glucose: CKD {mean_for('bgr','ckd'):.2f}; not-CKD {mean_for('bgr','notckd'):.2f}.",
    f"6. Hypertension marked yes in {htn_yes} of {ckd_n} CKD-labelled records ({htn_yes/ckd_n*100:.1f}%).",
    f"7. There are {int(df.isna().sum().sum())} missing cells; missingness should be considered when interpreting comparisons."
]
(OUT / "eda_insights.txt").write_text("\n".join(insights), encoding="utf-8")

print("\nEDA finished. See the outputs folder.")
print("\n".join(insights))
print("\nThis is descriptive analysis of an educational dataset, not a clinical diagnostic tool.")
