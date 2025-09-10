import pandas as pd
import joblib
import os

# Load your dataset
df = pd.read_csv("data/raw/parkinsons.data")

# Drop non-feature columns (like name, status)
X = df.drop(columns=["name", "status"])

# Compute mean values for all features
feature_means = X.mean()

# Save feature means to model/ folder
os.makedirs("model", exist_ok=True)
joblib.dump(feature_means, "model/feature_means.pkl")

print("Feature means saved successfully to model/feature_means.pkl")
