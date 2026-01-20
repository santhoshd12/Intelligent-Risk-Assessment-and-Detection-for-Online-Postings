# %%
import pandas as pd
import string
import spacy
from spacy.lang.en import English
from sklearn.feature_extraction.text import TfidfVectorizer
import ast

# Load dataset
fake_df = pd.read_csv(r"D:\fakejob\backend\fake_postings.csv")
print("Original Shape:", fake_df.shape)
print(fake_df.head())

# -------------------------------
# 1. Drop unnecessary columns
# -------------------------------
columns_to_delete = ["location", "salary_range", "employment_type", "industry"]
for col in columns_to_delete:
    if col in fake_df.columns:
        del fake_df[col]

print("After column deletion:", fake_df.shape)

# -------------------------------
# 2. Fill missing values with empty string
# -------------------------------
fake_df.fillna("", inplace=True)

# -------------------------------
# 3. Combine features into single text column
# -------------------------------
fake_df["text"] = (
    fake_df["title"].astype(str) + " " +
    fake_df["company_profile"].astype(str) + " " +
    fake_df["description"].astype(str) + " " +
    fake_df["requirements"].astype(str) + " " +
    fake_df["benefits"].astype(str)
)

# Drop the original text columns
fake_df.drop(columns=["title", "company_profile", "description", "requirements", "benefits"], inplace=True)

print("After combining text:", fake_df.head())

# -------------------------------
# 4. Tokenization + Lemmatization with spaCy
# -------------------------------
nlp = spacy.load("en_core_web_sm")
parser = English()

def spacy_tokenizer(sentence):
    doc = nlp(sentence)
    return [token.lemma_.lower() for token in doc]

fake_df["text"] = fake_df["text"].apply(spacy_tokenizer)

# -------------------------------
# 5. Save intermediate cleaned dataset
# -------------------------------
fake_df.to_csv("cleaned_fake_jobs.csv", index=False)
print("✅ Cleaned fake dataset saved as cleaned_fake_jobs.csv")

# -------------------------------
# 6. Reload and convert list back to string (important for TF-IDF)
# -------------------------------
df_fake = pd.read_csv("cleaned_fake_jobs.csv")

df_fake["text"] = df_fake["text"].apply(lambda x: ast.literal_eval(x) if isinstance(x, str) else x)
df_fake["text"] = df_fake["text"].apply(lambda x: " ".join(x))

print("✅ Final Fake Dataset Ready")
print(df_fake.head())

# -------------------------------
# 7. Convert text to TF-IDF features
# -------------------------------
cv = TfidfVectorizer(max_features=100, stop_words="english")
X_fake = cv.fit_transform(df_fake["text"])
df_fake_features = pd.DataFrame(X_fake.toarray(), columns=cv.get_feature_names_out())

# Concatenate with labels
df_fake_final = pd.concat([df_fake_features, df_fake[["fraudulent"]]], axis=1)

print("Final Shape:", df_fake_final.shape)
print(df_fake_final.head())

# Save final fake dataset
df_fake_final.to_csv("final_fake_jobs.csv", index=False)
print("✅ Final Fake Dataset saved as final_fake_jobs.csv")
