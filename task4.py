# Task 4 - Predictive Model using Scikit-learn (Spam Detection)
# Author: Your Name
# Internship: CODTECH

# =======================
# 1. Import Libraries
# =======================
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# =======================
# 2. Load Dataset
# =======================
# You can download dataset from: https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv
url = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv"
df = pd.read_csv(url, sep='\t', names=["label", "message"])

print("Dataset Loaded!")
print(df.head())

# =======================
# 3. Preprocessing
# =======================
X = df["message"]  # Features (text messages)
y = df["label"]    # Labels (spam/ham)

# Convert text into numerical features
vectorizer = CountVectorizer()
X_vectorized = vectorizer.fit_transform(X)

# =======================
# 4. Train-Test Split
# =======================
X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized, y, test_size=0.2, random_state=42
)

# =======================
# 5. Model Training
# =======================
model = MultinomialNB()
model.fit(X_train, y_train)

# =======================
# 6. Predictions
# =======================
y_pred = model.predict(X_test)

# =======================
# 7. Evaluation
# =======================
print("\nModel Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# =======================
# 8. Test with Your Own Message
# =======================
test_message = ["Congratulations! You've won a free ticket to Bahamas. Call now!"]
test_vector = vectorizer.transform(test_message)
prediction = model.predict(test_vector)
print("\nTest Message:", test_message[0])
print("Prediction:", prediction[0])
