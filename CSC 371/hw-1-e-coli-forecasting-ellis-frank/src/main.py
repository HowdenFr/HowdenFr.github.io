"""
Homework 1 Machine Learning
Authors Ellis and Frank 
Time: 
"""

import pandas as pd
import numpy as np
import statsmodels.api as sm
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import StandardScaler

# Load data
df = pd.read_csv("data/Huntington_2019_calibration_data.csv")

df["Lake_Turb_NTRU"] = np.log10(df["Lake_Turb_NTRU"])
df["WaveHt_Ft"] = np.sqrt(df["WaveHt_Ft"])
df["AirportRain48W_in"] = np.sqrt(df["AirportRain48W_in"])
df["EcoliAve_CFU"] = np.log10(df["EcoliAve_CFU"] + 1e-10)

X = df[["Lake_Temp_C", "Lake_Turb_NTRU", "WaveHt_Ft", "AirportRain48W_in", "LL_PreDay"]]
y = df["EcoliAve_CFU"]

df["Date"] = pd.to_datetime(df["Date"])
df = df.set_index("Date")

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.fit_transform(X_test)
model = LinearRegression()


model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print("Model coefficients:", model.coef_)
print("Model intercept:", model.intercept_)
print("Feature names and their coefficients:")
for feature, coef in zip(X.columns, model.coef_):
	print(f"{feature}: {coef}")


mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("Mean Squared Error:", mse)
print("R^2 Score:", r2)

plt.scatter(y_test, y_pred, alpha=0.7)
plt.xlabel("Actual values")
plt.ylabel("Predicted values")
plt.title("Linear Regression: Actual vs Predicted")
plt.savefig("Model Predictions")