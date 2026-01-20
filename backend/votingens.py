# %%
import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from xgboost import XGBClassifier
import json
import seaborn as sns
import matplotlib.pyplot as plt

# ---------------------------
# 1. Load cleaned datasets
# ---------------------------
main_df = pd.read_csv(r"D:\fakejob\backend\cleaned_jobs.csv")       # cleaned main dataset
fake_df = pd.read_csv(r"D:\fakejob\backend\cleaned_fake_jobs.csv")  # cleaned fake postings dataset

print("Main Dataset Shape:", main_df.shape)
print("Fake Dataset Shape:", fake_df.shape)

# ---------------------------
# 2. Combine datasets
# ---------------------------
df = pd.concat([main_df, fake_df], axis=0).reset_index(drop=True)
print("Combined Dataset Shape:", df.shape)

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
# 5. Train Random Forest
# ---------------------------
rfc = RandomForestClassifier(
    n_estimators=100,
    criterion="entropy",
    oob_score=True,
    n_jobs=-1,
    random_state=42
)
rfc.fit(X_train, y_train)
print("Random Forest trained. OOB Score:", rfc.oob_score_)

# ---------------------------
# 6. Train XGBoost
# ---------------------------
xgb = XGBClassifier(
    n_estimators=200,
    learning_rate=0.1,
    max_depth=6,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    eval_metric="logloss"
)
xgb.fit(X_train, y_train)
print("XGBoost trained.")

# ---------------------------
# 7. Combine into Voting Ensemble
# ---------------------------
ensemble_model = VotingClassifier(
    estimators=[('rf', rfc), ('xgb', xgb)],
    voting='soft',   # use probabilities
    n_jobs=-1
)
ensemble_model.fit(X_train, y_train)
print("Voting Ensemble trained.")

# ---------------------------
# 8. Evaluation
# ---------------------------
y_pred = ensemble_model.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print("Ensemble Accuracy:", acc*100)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", cbar=False)
plt.title("Confusion Matrix - Voting Ensemble")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# ---------------------------
# 9. Save Ensemble Model + TF-IDF Vectorizer
# ---------------------------
joblib.dump(ensemble_model, "ensemble_model.joblib")
joblib.dump(cv, "TFIDF_vectorizer.joblib")
print("✅ Ensemble model and TF-IDF vectorizer saved!")

# ---------------------------
# 10. Save results to JSON
# ---------------------------
results = {
    "total_samples": int(len(df)),
    "real_jobs": int(np.sum(df["fraudulent"]==0)),
    "fake_jobs": int(np.sum(df["fraudulent"]==1)),
    "model_accuracy": float(acc),
    "confusion_matrix": cm.tolist()
}

with open("ensemble_results.json", "w") as f:
    json.dump(results, f, indent=4)

print("✅ Results saved to ensemble_results.json")
print(json.dumps(results, indent=4))
