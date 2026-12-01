import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def generate_charts(input_file="cleaned_data.csv", output_folder="charts_output"):
    print("--- [3/4] GENERATING VISUALIZATIONS ---")
    
    os.makedirs(output_folder, exist_ok=True)
    
    print(f"Loading {input_file}...")
    df = pd.read_csv(input_file)
    

    sns.set_theme(style="whitegrid")

    print("Generating Monthly Revenue Chart...")
  
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    monthly = df.groupby(df["Order_Date"].dt.to_period("M"))["Net_Revenue"].sum().reset_index()
    monthly["Order_Date"] = monthly["Order_Date"].astype(str)
    
    plt.figure(figsize=(10, 5))
    plt.plot(monthly["Order_Date"], monthly["Net_Revenue"], marker='o', color='blue', linewidth=2)
    plt.title("Monthly Net Revenue Trend", fontsize=14, fontweight="bold")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f"{output_folder}/1_monthly_revenue.png", dpi=300)
    plt.close()

    print("Generating Regional Profit Chart...")
    plt.figure(figsize=(10, 6))
    region_profit = df.groupby("Region")["Profit"].sum().sort_values(ascending=False)
    sns.barplot(x=region_profit.index, y=region_profit.values, hue=region_profit.index, palette="viridis", legend=False)
    plt.title("Total Profit by Region", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(f"{output_folder}/2_regional_profit.png", dpi=300)
    plt.close()

   
    print("Generating Category Revenue Chart...")
    plt.figure(figsize=(8, 8))
    category_rev = df.groupby("Category")["Net_Revenue"].sum()
    plt.pie(category_rev, labels=category_rev.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette("pastel"))
    plt.title("Revenue Share by Category", fontsize=14, fontweight="bold")
    plt.tight_layout()
    plt.savefig(f"{output_folder}/3_category_share.png", dpi=300)
    plt.close()

    print(f"Success! All charts saved in the '{output_folder}' folder.\n")

if __name__ == "__main__":
    generate_charts()