
import sqlite3
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

DATABASE_NAME = "stockalert.db"


def predict_medicine_demand():
    connection = sqlite3.connect(DATABASE_NAME)

    query = """
        SELECT name, quantity, minimum_stock
        FROM medicines
    """

    medicines = pd.read_sql_query(query, connection)
    connection.close()

    predictions = []

    for _, medicine in medicines.iterrows():

        current_stock = int(medicine["quantity"])
        minimum_stock = int(medicine["minimum_stock"])

        estimated_daily_usage = max(
            1,
            round(minimum_stock / 10)
        )

        predicted_demand = estimated_daily_usage * 30

        remaining_stock = current_stock - predicted_demand

        if remaining_stock <= 0:
            status = "High Risk"
        elif remaining_stock <= minimum_stock:
            status = "Medium Risk"
        else:
            status = "Healthy Stock"

        predictions.append({
            "medicine": medicine["name"],
            "current_stock": current_stock,
            "predicted_30_day_demand": predicted_demand,
            "estimated_remaining_stock": remaining_stock,
            "status": status
        })

    return predictions
