import math
import pandas as pd


def mean(lst):
  return sum(lst) / len(lst) if lst else 0.0


def variance(lst):
  if len(lst) < 2:
    return 0.0
  m = mean(lst)
  return sum((x - m) ** 2 for x in lst) / (len(lst) - 1)


def median(lst):
  if not lst:
    return 0.0
  sorted_lst = sorted(lst)
  n = len(sorted_lst)
  mid = n // 2
  if n % 2 == 0:
    return (sorted_lst[mid - 1] + sorted_lst[mid]) / 2.0
  return sorted_lst[mid]


def cohens_d(group1, group2):
  n1, n2 = len(group1), len(group2)
  if n1 < 2 or n2 < 2:
    return 0.0
  var1, var2 = variance(group1), variance(group2)
  pooled_se = math.sqrt(((n1 - 1) * var1 + (n2 - 1) * var2) / (n1 + n2 - 2))
  if pooled_se == 0:
    return 0.0
  return (mean(group1) - mean(group2)) / pooled_se

df = pd.read_csv("../data/ifnd_features_master.csv")

exclude_cols = [
    "row_id",
    "text",
    "label_binary",
    "Web",
    "Category",
    "year",
    "month",
    "year_month",
    "date_quality",
]
feature_cols = [c for c in df.columns if c not in exclude_cols]

results = []
real_df = df[df["label_binary"] == 0]
fake_df = df[df["label_binary"] == 1]

for col in feature_cols:
  r_vals = real_df[col].tolist()
  f_vals = fake_df[col].tolist()

  results.append({
      "Feature": col,
      "Real Mean": round(mean(r_vals), 4),
      "Fake Mean": round(mean(f_vals), 4),
      "Real Median": round(median(r_vals), 4),
      "Fake Median": round(median(f_vals), 4),
      "Cohens d": round(cohens_d(r_vals, f_vals), 4),
  })

summary_df = pd.DataFrame(results)
summary_df.to_csv("univariate_summary_results.csv", index=False)
print(summary_df.to_string())

import matplotlib.pyplot as plt
import seaborn as sns

summary_df['abs_d'] = summary_df['Cohens d'].abs()
plot_df = summary_df.sort_values(by='abs_d', ascending=False)


plt.figure(figsize=(10, 8))
sns.barplot(
    x="Cohens d", 
    y="Feature", 
    data=plot_df, 
    palette="coolwarm",
    hue="Feature",
    legend=False
)


plt.axvline(0, color='black', linewidth=1)
plt.axvline(0.5, color='red', linestyle='--', alpha=0.6, label='Medium Effect Threshold (0.5)')
plt.axvline(-0.5, color='red', linestyle='--', alpha=0.6)
plt.axvline(0.2, color='gray', linestyle=':', alpha=0.6, label='Small Effect Threshold (0.2)')
plt.axvline(-0.2, color='gray', linestyle=':', alpha=0.6)


plt.title("Cohen's d Effect Size by Linguistic Feature", fontsize=14, pad=15)
plt.xlabel("Cohen's d Score (Positive = Higher in Real News, Negative = Higher in Fake News)", fontsize=12)
plt.ylabel("Dataset Feature", fontsize=12)
plt.legend(loc="lower right")
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.tight_layout()


plt.savefig("cohens_d_plot.png", dpi=300)
