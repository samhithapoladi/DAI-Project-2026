import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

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

X_train, X_test, y_train, y_test = train_test_split(
    df[feature_cols], df["label_binary"], test_size=0.2, random_state=42
)

scaler = StandardScaler()
model = LogisticRegression(max_iter=1000, random_state=42).fit(
    scaler.fit_transform(X_train), y_train
)

perm = permutation_importance(
    model, scaler.transform(X_test), y_test, n_repeats=10, random_state=42
)
perm_df = pd.DataFrame(
    {"Feature": feature_cols, "Importance": perm.importances_mean}
).sort_values(by="Importance", ascending=True)

perm_df.to_csv("permutation_importance_scores.csv", index=False)
print("Saved permutation scores to 'permutation_importance_scores.csv'.")

plt.figure(figsize=(8, 5))
plt.barh(perm_df["Feature"], perm_df["Importance"], color="darkorange")
plt.title("Permutation Feature Importance")
plt.xlabel("Mean Accuracy Drop")
plt.tight_layout()
plt.savefig("permutation_importance_plot.png", dpi=300)
plt.close()

print("Saved permutation_importance_plot.png successfully.")
