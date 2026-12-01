import unittest
import pandas as pd
from data_cleaner import clean_and_engineer_data

class TestDataPipeline(unittest.TestCase):
    
    def test_clean_data_output(self):
        print("\n--- [TEST] RUNNING AUTOMATED TEST ---")
        
 
        clean_and_engineer_data()
        
        df = pd.read_csv("cleaned_data.csv")
        
        self.assertEqual(df["Units"].isnull().sum(), 0, "Units column has missing values!")
        self.assertEqual(df["Price"].isnull().sum(), 0, "Price column has missing values!")
  
        first_row = df.iloc[0]
        expected_revenue = first_row["Units"] * first_row["Price"]
       
        self.assertLessEqual(first_row["Net_Revenue"], expected_revenue, "Revenue math is broken!")
        
        self.assertGreater(len(df), 0, "Dataset is empty!")
        
        print("SUCCESS: All pipeline tests passed successfully!")

if __name__ == "__main__":
    unittest.main()