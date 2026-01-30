import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import joblib

# Load dataset
df = pd.read_csv("rwanda_house_prices_dataset.csv")

# Correct column names
X = df[["bedrooms", "sqm", "location"]]
y = df["price_rwf"]

# Preprocessing
preprocessor = ColumnTransformer(
    transformers=[
        ("location", OneHotEncoder(handle_unknown="ignore"), ["location"])
    ],
    remainder="passthrough"
)

model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", LinearRegression())
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model.fit(X_train, y_train)

score = model.score(X_test, y_test)
print(f"📊 Model R² Score: {score:.2f}")

joblib.dump(model, "house_price_model.pkl")
print("💾 Model saved as house_price_model.pkl")
