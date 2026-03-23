import pandas as pd
import os
from datetime import datetime

FILE = "market.csv"

def init_file():
    if not os.path.exists(FILE):
        df = pd.DataFrame(columns=[
            "Date","Product","Price","Demand"
        ])
        df.to_csv(FILE,index=False)

def add_data(product, price, demand):

    init_file()
    df = pd.read_csv(FILE)

    today = datetime.now().strftime("%Y-%m-%d")

    new = {
        "Date":today,
        "Product":product,
        "Price":price,
        "Demand":demand
    }

    df = pd.concat([df,pd.DataFrame([new])],ignore_index=True)
    df.to_csv(FILE,index=False)