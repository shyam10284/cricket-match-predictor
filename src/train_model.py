import pandas as pd
import joblib
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# -------------------------
# PATHS
# -------------------------
PROJECT_ROOT = Path(r"D:\Users\harkh\Cricket Project")
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "ipl_master_dataset_advanced.csv"
MODEL_DIR = PROJECT_ROOT / "models"
MODEL_DIR.mkdir(exist_ok=True)

MODEL_PATH = MODEL_DIR / "ipl_model.pkl"

# -------------------------
# LOAD DATA
# -------------------------
df = pd.read_csv(DATA_PATH)

if "Year" in df.columns:
    df["Year"] = pd.to_datetime(df["Year"]).dt.year

X = df.drop(columns=["target"])
y = df["target"]

# -------------------------
# TRAIN / TEST SPLIT
# -------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# -------------------------
# MODEL
# -------------------------
model = LogisticRegression(max_iter=2000)
model.fit(X_train, y_train)

# -------------------------
# EVALUATION
# -------------------------
preds = model.predict(X_test)
acc = accuracy_score(y_test, preds)

print("✅ Model training complete")
print("Accuracy:", acc)

# -------------------------
# SAVE MODEL
# -------------------------
joblib.dump(model, MODEL_PATH)
print("✅ Model saved at:", MODEL_PATH)
