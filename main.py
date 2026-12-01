from data_generator import generate_raw_data
from data_cleaner import clean_and_engineer_data
from visualizations import generate_charts
from database_manager import create_database, run_sql_analytics
from schema_builder import build_data_dictionary
import test_pipeline # To run the tests

def run_pipeline():
    print("========================================")
    print("STARTING ENTERPRISE PIPELINE")
    print("========================================\n")
    
    generate_raw_data()
    clean_and_engineer_data()
    generate_charts()
    create_database()
    run_sql_analytics()
    build_data_dictionary()
    
    print("========================================")
    print("PIPELINE COMPLETED SUCCESSFULLY!")
    print("========================================")

if __name__ == "__main__":
    run_pipeline()