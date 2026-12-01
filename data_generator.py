import pandas as pd
import numpy as np
import random 
from datetime import date,timedelta

def generate_raw_data(filename="raw_data.csv"):
    print("---[1/4 GENERATING RAW DATA---]")

    regions=["North America", "Europe","Asia", "Africa", "South America"]
    categories=["Electronics", "Apparel", "Home", "Automotive","Healthcare"]
    shipping_mode=["Air","Sea","Ground","Express"]

    data_list=[]
    start_date=date(2025, 1, 1)

    for i  in range(6000):
        order_id=f"ORD-{10000+i}"
        region=random.choice(regions)
        category=random.choice(categories)
        units=random.randint(1,30)
        price=random.choice([15.50,99.99,250.00,1200.00])
        discount=random.choice([0.0,0.05,0.10,0.20])
        shipping=random.choice(shipping_mode)
        order_date=start_date+timedelta(days=random.randint(0,729))

        if random.random()<0.05:price=np.nan
        if random.random()<0.05:units=np.nan

        record={
            "Order_ID":order_id,  "Order_Date":order_date, "Region":region,
            "Category":category, "Units":units,"Price":price,
            "Discount":discount, "Shipping":shipping
        }
        data_list.append(record)

    df=pd.DataFrame(data_list)

    df.to_csv(filename, index=False)
    print(f"Success:Generated{len(df)}rows and saved to{filename}.\n")

if __name__=="__main__":
 generate_raw_data()