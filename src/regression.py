
from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import joblib

from sklearn.model_selection import train_test_split, KFold, cross_val_score
from sklearn.linear_model import LinearRegression

from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)

# 1. Locate project directory
PROJECT_DIR = Path(__file__).resolve().parents[1]

# 2. Load cleaned dataset
DATA_FILE = (
    PROJECT_DIR
    / "data"
    / "processed"
    / "cleaned_startup.csv"
)

df = pd.read_csv(DATA_FILE)

# 3. Define input and target variables
features = [
    "rd_spend",
    "administration",
    "marketing_spend"
]

target = "profit"

X = df[features]
y = df[target]

# 5-Fold Cross Validation
cv = KFold(n_splits=5, shuffle=True, random_state=42)

cv_scores = cross_val_score(
    LinearRegression(),
    X,
    y,
    cv=cv,
    scoring="r2"
)

print("\n5-Fold CV R2 Scores:", cv_scores)
print("Mean CV R2:", round(cv_scores.mean(), 4))
print("Std CV R2:", round(cv_scores.std(), 4))

# 4. Verify data
if X.isnull().any().any() or y.isnull().any():
    raise ValueError("Missing values found. Clean the data first.")

if len(df) < 5:
    raise ValueError("Not enough records for regression.")

print("Dataset loaded:", df.shape)

# 5. Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# 6. Create and train regression model
model = LinearRegression()

model.fit(X_train, y_train)

print("\nRegression model trained successfully!")

# 7. Predict test data
y_pred = model.predict(X_test)

# 8. Evaluate model
r2 = r2_score(y_test, y_pred)

mae = mean_absolute_error(y_test, y_pred)

rmse = np.sqrt(
    mean_squared_error(y_test, y_pred)
)

print("\n========== MODEL EVALUATION ==========")

print("R2 Score:", round(r2, 4))
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))

# 9. Display regression coefficients
print("\n========== REGRESSION EQUATION ==========")

print("Intercept:", model.intercept_)

for feature, coefficient in zip(
    features,
    model.coef_
):
    print(feature, ":", coefficient)

# 10. Create output directory
OUTPUT_DIR = PROJECT_DIR / "outputs"
FIGURE_DIR = OUTPUT_DIR / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

# 11. Save model metrics
metrics = pd.DataFrame({
    "Metric": ["R2 Score", "MAE", "RMSE"],
    "Value": [r2, mae, rmse]
})

metrics.to_csv(
    OUTPUT_DIR / "model_metrics.csv",
    index=False
)

# 12. Save regression coefficients
coefficients = pd.DataFrame({
    "Feature": features,
    "Coefficient": model.coef_
})

coefficients.to_csv(
    OUTPUT_DIR / "regression_coefficients.csv",
    index=False
)

# 13. Save test predictions
test_results = pd.DataFrame({
    "Actual_Profit": y_test.values,
    "Predicted_Profit": y_pred
})

test_results.to_csv(
    OUTPUT_DIR / "test_predictions.csv",
    index=False
)

# 14. Actual vs predicted graph
plt.figure(figsize=(8, 6))

plt.scatter(y_test, y_pred)

min_value = min(y_test.min(), y_pred.min())
max_value = max(y_test.max(), y_pred.max())

plt.plot(
    [min_value, max_value],
    [min_value, max_value],
    linestyle="--"
)

plt.xlabel("Actual Profit")
plt.ylabel("Predicted Profit")
plt.title("Actual vs Predicted Profit")

plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "07_actual_vs_predicted.png"
)

plt.show()
plt.close()

# 15. Residual plot
residuals = y_test.values - y_pred

plt.figure(figsize=(8, 6))

plt.scatter(y_pred, residuals)
plt.axhline(y=0, linestyle="--")

plt.xlabel("Predicted Profit")
plt.ylabel("Residual")
plt.title("Regression Residual Plot")

plt.tight_layout()

plt.savefig(
    FIGURE_DIR / "08_residual_plot.png"
)

plt.show()
plt.close()

# 16. Train final model using all available records
final_model = LinearRegression()

final_model.fit(X, y)

# 16A. Export final model coefficients
final_coefficients = pd.DataFrame({
    "Feature": ["Intercept"] + features,
    "Coefficient": [final_model.intercept_, *final_model.coef_]
})

final_coefficients.to_csv(
    OUTPUT_DIR / "final_model_coefficients.csv",
    index=False
)

print("\nFinal model coefficients saved successfully!")

# 17. Save final trained model
joblib.dump(
    final_model,
    OUTPUT_DIR / "profit_model.joblib"
)

# 18. Predict the two assignment cases
new_startups = pd.DataFrame({
    "rd_spend": [21892.92, 23940.93],
    "administration": [81910.77, 96489.63],
    "marketing_spend": [164270.70, 137001.10]
})

predictions = final_model.predict(new_startups)

prediction_results = new_startups.copy()

prediction_results["predicted_profit"] = predictions

prediction_results.insert(
    0,
    "case",
    ["Case 1", "Case 2"]
)

prediction_results.to_csv(
    OUTPUT_DIR / "profit_predictions.csv",
    index=False
)

print("\n========== FINAL PROFIT PREDICTIONS ==========")

print(prediction_results.to_string(index=False))

print("\nREGRESSION ANALYSIS COMPLETED!")
print("Results saved inside outputs folder.")
