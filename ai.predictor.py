import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import os

def predict_future_sales(input_file="cleaned_data.csv", output_folder="charts_output"):
    print("--- [5/5] RUNNING AI PREDICTOR ---")
    
    df = pd.read_csv(input_file)
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    
    monthly = df.groupby(df["Order_Date"].dt.to_period("M"))["Net_Revenue"].sum().reset_index()
    monthly["Month_Num"] = np.arange(monthly.shape[0])
    
    print("Training the AI model (Linear Regression)...")
    X = monthly[["Month_Num"]]
    y = monthly["Net_Revenue"]
    
    model = LinearRegression()
    model.fit(X, y)
    
    last_month_num = monthly["Month_Num"].max()
    future_months = np.arange(last_month_num + 1, last_month_num + 7).reshape(-1, 1)
    predictions = model.predict(future_months)
    
    print("AI has analyzed the data and predicted the next 6 months!")
    
    plt.figure(figsize=(12, 6))
    plt.plot(monthly["Month_Num"], y, label="Actual Historical Data", color="blue", marker="o")
    plt.plot(future_months, predictions, label="AI Prediction (Next 6 Months)", color="red", linestyle="--", marker="x")
    
    plt.title("AI Sales Forecast using Machine Learning", fontsize=16, fontweight="bold")
    plt.xlabel("Time (Months)")
    plt.ylabel("Net Revenue ($)")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()
    
    plt.savefig(f"{output_folder}/4_ai_prediction.png", dpi=300)
    print(f"Success! AI Chart saved to {output_folder}/4_ai_prediction.png\n")
    plt.close()

if __name__ == "__main__":
    predict_future_sales()
