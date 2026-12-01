import pandas as pd
import os

def build_data_dictionary(csv_file="cleaned_data.csv", output_file="Data_Dictionary.md"):
    print("--- [DOCS] BUILDING DATA DICTIONARY ---")
    
    df = pd.read_csv(csv_file)
    
    descriptions = {
        "Order_ID": "Unique identifier for the transaction.",
        "Order_Date": "Date the order was placed.",
        "Region": "Geographic region of the customer.",
        "Category": "Product category (Electronics, Apparel, etc.).",
        "Units": "Number of items purchased.",
        "Price": "Selling price per unit.",
        "Net_Revenue": "Total revenue after discounts.",
        "Profit": "Net revenue minus product cost and shipping.",
        "Profit_Margin": "Percentage of profit relative to revenue."
    }

    markdown_content = "# Project Data Dictionary\n\n"
    markdown_content += "This document outlines the schema of the generated retail dataset.\n\n"
    markdown_content += "| Column Name | Data Type | Description |\n"
    markdown_content += "| :--- | :--- | :--- |\n"
    
    for column in df.columns:
        dtype = str(df[column].dtype)
        desc = descriptions.get(column, "No description available.")
        markdown_content += f"| **{column}** | `{dtype}` | {desc} |\n"
        
    markdown_content += f"\n**Total Rows:** {len(df)}\n"
    
    with open(output_file, "w") as f:
        f.write(markdown_content)
        
    print(f"Success! Data dictionary saved to {output_file}")

if __name__ == "__main__":
    build_data_dictionary()