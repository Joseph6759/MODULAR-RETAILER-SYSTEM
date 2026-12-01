import pandas as pd
import sqlite3
import xlsxwriter

def build_excel_report(db_name="retail_data.db", excel_file="Final_Executive_Report.xlsx"):
    print("--- [EXCEL] EXPORTING SQL DATA TO EXCEL ---")
    
    conn = sqlite3.connect(db_name)
    
    query = "SELECT * FROM Sales"
    df = pd.read_sql_query(query, conn)
    conn.close()
    
    print(f"Fetched {len(df)} rows from the database.")
    
    writer = pd.ExcelWriter(excel_file, engine='xlsxwriter')
    workbook = writer.book
    
    df.to_excel(writer, sheet_name='Raw_Data', index=False)
    worksheet = writer.sheets['Raw_Data']
    
    format_high = workbook.add_format({'bg_color': '#C6EFCE', 'font_color': '#006100'})
    format_low = workbook.add_format({'bg_color': '#FFC7CE', 'font_color': '#9C0006'})
   
    worksheet.conditional_format('H2:H7000', {
        'type': 'cell',
        'criteria': '>',
        'value': 1000,
        'format': format_high
    })
    worksheet.conditional_format('H2:H7000', {
        'type': 'cell',
        'criteria': '<',
        'value': 0,
        'format': format_low
    })
 
   
    region_summary = df.groupby('Region')[['Net_Revenue', 'Profit']].sum().reset_index()
    region_summary.to_excel(writer, sheet_name='Regional_Summary', index=False)
    
    ws_chart = workbook.add_worksheet('Charts')

    ws_chart.write(0, 0, 'Region')
    ws_chart.write(0, 1, 'Total Profit')
    for i, row in region_summary.iterrows():
        ws_chart.write(i+1, 0, row['Region'])
        ws_chart.write(i+1, 1, row['Profit'])
        
    chart = workbook.add_chart({'type': 'column'})
    chart.add_series({
        'name': 'Total Profit by Region',
        'categories': ['Charts', 1, 0, len(region_summary), 0],
        'values':     ['Charts', 1, 1, len(region_summary), 1],
    })
    chart.set_title({'name': 'Profit by Region'})
    chart.set_style(11) 
    
    ws_chart.insert_chart('D2', chart)
    
    writer.close()
    print(f"Success! Generated massive Excel report: {excel_file}\n")

if __name__ == "__main__":
    build_excel_report()