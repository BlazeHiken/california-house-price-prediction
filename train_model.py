# train_model.py

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load dataset
df = pd.read_csv("data/housing.csv")

# Feature engineering
df["rooms_per_household"] = df["total_rooms"] / df["households"]
df["bedrooms_per_room"] = df["total_bedrooms"] / df["total_rooms"]
df["population_per_household"] = df["population"] / df["households"]

# One-hot encoding
df = pd.get_dummies(df, columns=["ocean_proximity"])

# Split
X = df.drop("median_house_value", axis=1)
y = df["median_house_value"]

# Save feature order
feature_names = X.columns.tolist()
joblib.dump(feature_names, "models/feature_names.joblib")

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Train model
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "models/house_price_model.joblib")

print("Model trained successfully!")