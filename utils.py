import pandas as pd
from datetime import datetime

def load_data():
    df = pd.read_csv("data.csv")
    df["last_recharge"] = pd.to_datetime(df["last_recharge"])
    return df

def churn_risk(df):
    today = datetime(2026, 4, 1)
    
    df["days_since_recharge"] = (today - df["last_recharge"]).dt.days
    
    df["churn"] = (
        (df["days_since_recharge"] > 30) |
        (df["balance"] < 50)
    )
    
    return df