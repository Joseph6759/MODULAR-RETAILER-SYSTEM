import sqlite3
import pandas as pd
import os

DB_NAME = "retail_data.db"
CSV_FILE = "cleaned_data.csv"

def create_database():
    print("--- [DATABASE] BUILDING SQL DATABASE ---")
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    print("Creating table structure...")
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Sales (
            Order_ID TEXT PRIMARY KEY,
            Order_Date TEXT,
            Region TEXT,
            Category TEXT,
            Units INTEGER,
            Price REAL,
            Net_Revenue REAL,
            Profit REAL,
            Profit_Margin REAL
        )
    ''')
 
    print(f"Reading {CSV_FILE}...")
    df = pd.read_csv(CSV_FILE)

    df_clean = df.drop_duplicates(subset=['Order_ID'])
    
    print(f"Inserting {len(df_clean)} rows into the database...")
    
    df_sql = df_clean[['Order_ID', 'Order_Date', 'Region', 'Category', 'Units', 'Price', 'Net_Revenue', 'Profit', 'Profit_Margin']]
    
  
    df_sql.to_sql('Sales', conn, if_exists='replace', index=False)
    
    conn.commit()
    conn.close()
    print(f"Success! Database '{DB_NAME}' created.\n")


def run_sql_analytics():
    print("--- [DATABASE] RUNNING COMPLEX SQL QUERIES ---")
    conn = sqlite3.connect(DB_NAME)
    
    query1 = """
        SELECT Region, 
               ROUND(SUM(Net_Revenue), 2) as Total_Revenue,
               ROUND(SUM(Profit), 2) as Total_Profit
        FROM Sales
        GROUP BY Region
        ORDER BY Total_Revenue DESC;
    """
    print("\n1. Region Performance (GROUP BY):")
    print(pd.read_sql_query(query1, conn).to_string(index=False))
    
    query2 = """
        SELECT Category, 
               ROUND(AVG(Profit_Margin), 2) as Avg_Margin
        FROM Sales
        GROUP BY Category
        HAVING Avg_Margin > 60
        ORDER BY Avg_Margin DESC;
    """
    print("\n2. High-Margin Categories (HAVING):")
    print(pd.read_sql_query(query2, conn).to_string(index=False))
    
    query3 = """
        SELECT Order_ID, Order_Date, Region, Profit
        FROM Sales
        ORDER BY Profit DESC
        LIMIT 5;
    """
    print("\n3. Top 5 Most Profitable Orders (ORDER BY + LIMIT):")
    print(pd.read_sql_query(query3, conn).to_string(index=False))

    conn.close()
    print("\nSQL Analytics Complete!")

if __name__ == "__main__":
    create_database()
    run_sql_analytics()