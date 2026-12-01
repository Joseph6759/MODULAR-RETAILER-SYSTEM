import pandas as pd
import numpy as np

def clean_and_engineer_data(input_file="raw_data.csv", output_file="cleaned_data.csv"):
    print("--- [2/4] CLEANING & ENGINEERING DATA ---")
    
    print(f"Loading {input_file}...")
    df = pd.read_csv(input_file)
    
    original_rows = len(df)
    
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    df = df.dropna(subset=["Order_Date"])
    
    df["Units"] = df["Units"].fillna(df["Units"].median())
    df["Price"] = df["Price"].fillna(df["Price"].median())
    
    print("Calculating Revenue and Profit metrics...")
    df["Gross_Revenue"] = df["Units"] * df["Price"]
    df["Discount_Amount"] = df["Gross_Revenue"] * df["Discount"]
    df["Net_Revenue"] = df["Gross_Revenue"] - df["Discount_Amount"]
    
    df["Unit_Cost"] = df["Price"] * 0.60 
    df["Total_Cost"] = df["Units"] * df["Unit_Cost"]
    df["Profit"] = df["Net_Revenue"] - df["Total_Cost"]
    
    df["Profit_Margin"] = np.where(df["Net_Revenue"] > 0, (df["Profit"] / df["Net_Revenue"]) * 100, 0)
    
    # Add Month for grouping later
    df["Month"] = df["Order_Date"].dt.month_name()
    
    df.to_csv(output_file, index=False)
    
    print(f"Cleaning complete! Removed {original_rows - len(df)} invalid rows.")
    print(f"Saved clean data to {output_file}.\n")

if __name__ == "__main__":
    clean_and_engineer_data()