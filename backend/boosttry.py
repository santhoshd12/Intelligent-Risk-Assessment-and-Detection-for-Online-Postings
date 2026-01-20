# %%
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from xgboost import XGBClassifier
import seaborn as sns
import matplotlib.pyplot as plt
import joblib
import json
import numpy as np

# ---------------------------
# 1. Load both cleaned datasets
# ---------------------------
main_df = pd.read_csv(r"D:\fakejob\backend\cleaned_jobs.csv")          # cleaned main dataset
fake_df = pd.read_csv(r"D:\fakejob\backend\cleaned_fake_jobs.csv")     # cleaned fake dataset

print("Main Dataset:", main_df.shape)
print("Fake Dataset:", fake_df.shape)

# ---------------------------
# 2. Combine datasets
# ---------------------------
df = pd.concat([main_df, fake_df], axis=0).reset_index(drop=True)
print("Final Combined Dataset:", df.shape)

# ---------------------------
# 3. TF-IDF Vectorization
# ---------------------------
cv = TfidfVectorizer(max_features=5000, stop_words="english")

X = cv.fit_transform(df["text"])
y = df["fraudulent"]

print("Final Feature Shape:", X.shape)

# ---------------------------
# 4. Train-Test Split
# ---------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# ---------------------------
# 5. Train XGBoost Classifier
# ---------------------------
xgb = XGBClassifier(
    n_estimators=200,
    learning_rate=0.1,
    max_depth=6,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    use_label_encoder=False,
    eval_metric="logloss"
)

xgb.fit(X_train, y_train)

# ---------------------------
# 6. Evaluation
# ---------------------------
y_pred = xgb.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print("✅ XGBoost Accuracy:", acc * 100)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, cmap="Blues", fmt="d", cbar=False)
plt.title("Confusion Matrix - XGBoost")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# ---------------------------
# 7. Save Model + Vectorizer
# ---------------------------
joblib.dump(xgb, "XGB_model.joblib")
joblib.dump(cv, "TFIDF_vectorizer.joblib")

# ---------------------------
# 8. Save Results to JSON
# ---------------------------
results = {
    "total_samples": int(len(df)),
    "real_jobs": int(np.sum(df["fraudulent"] == 0)),
    "fake_jobs": int(np.sum(df["fraudulent"] == 1)),
    "model_accuracy": float(acc),
    "confusion_matrix": cm.tolist()
}

with open("xgb_results.json", "w") as f:
    json.dump(results, f, indent=4)

print("📂 Model, Vectorizer, and Results saved successfully!")
print(json.dumps(results, indent=4))
