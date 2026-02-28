import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, roc_auc_score

# ======================================================
#  Train Test
# ======================================================


def train_model(X, y):

   # Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Logistic Regression Model
    model = LogisticRegression(max_iter=1000)

    model.fit(X_train, y_train)

    # Predictions
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    # Evaluation Metrics
    accuracy = accuracy_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_prob)

    print("Model Accuracy:", accuracy)
    print("ROC-AUC Score:", roc_auc)
    print("\nClassification Report:\n", classification_report(y_test, y_pred))

    return model

# ======================================================
#  Save model
# ======================================================


def save_model(model, path):
    # Create folder if it does not exist
    os.makedirs(os.path.dirname(path), exist_ok=True)
    
    joblib.dump(model, path)
    
    print(f"Model saved successfully at: {path}")
