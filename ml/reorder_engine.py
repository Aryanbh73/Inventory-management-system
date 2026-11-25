import sys
import os

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

BACKEND_PATH = os.path.join(
    PROJECT_ROOT,
    "backend"
)

ML_PATH = os.path.join(
    PROJECT_ROOT,
    "ml"
)

if BACKEND_PATH not in sys.path:
    sys.path.insert(0, BACKEND_PATH)
if ML_PATH not in sys.path:
    sys.path.insert(0, ML_PATH)

import pandas as pd
from database import get_db_connection
from forecast import forecast_product, batch_forecast_all


def get_all_products():
    connection = get_db_connection()
    query = """
        SELECT
            p.product_id,
            p.product_name,
            p.category,
            p.current_stock,
            p.minimum_stock,
            p.purchase_price,
            s.supplier_name
        FROM products p
        LEFT JOIN suppliers s
            ON p.supplier_id = s.supplier_id
        ORDER BY p.product_name
    """
    df = pd.read_sql(query, connection)
    connection.close()
    return df


def calculate_reorder_quantity(
    current_stock,
    forecast_demand,
    safety_stock
):
    required_stock = (
        forecast_demand +
        safety_stock
    )
    reorder_quantity = (
        required_stock -
        current_stock
    )
    return max(
        0,
        round(reorder_quantity)
    )


def generate_reorder_recommendations():
    """Generates comprehensive reorder recommendations using fast batch forecasting."""
    products = get_all_products()
    if products.empty:
        return pd.DataFrame()

    # Fast batch 30-day forecast for all products simultaneously
    batch_df = batch_forecast_all(30, products_df=products)
    forecast_map = dict(zip(batch_df["product_id"], batch_df["30_day_forecast"]))

    recommendations = []

    for _, product in products.iterrows():
        product_id = int(product["product_id"])
        current_stock = int(product["current_stock"] or 0)
        minimum_stock = int(product["minimum_stock"] or 0)

        # Safety stock buffer
        safety_stock = max(minimum_stock, 5)

        # Fast 30-day demand lookup
        forecast_30 = forecast_map.get(product_id, 0)

        reorder_quantity = calculate_reorder_quantity(
            current_stock,
            forecast_30,
            safety_stock
        )

        if current_stock == 0:
            status = "OUT OF STOCK"
        elif current_stock <= minimum_stock:
            status = "CRITICAL REORDER"
        elif reorder_quantity > 0:
            status = "REORDER"
        else:
            status = "HEALTHY"

        recommendations.append({
            "product_id": product_id,
            "product_name": product["product_name"],
            "category": product["category"],
            "supplier": product["supplier_name"] or "Unknown",
            "current_stock": current_stock,
            "minimum_stock": minimum_stock,
            "forecast_30_days": forecast_30,
            "safety_stock": safety_stock,
            "recommended_order": reorder_quantity,
            "purchase_price": float(product["purchase_price"] or 0),
            "status": status
        })

    return pd.DataFrame(recommendations)


if __name__ == "__main__":
    import time
    t0 = time.time()
    recs = generate_reorder_recommendations()
    elapsed = time.time() - t0
    print(f"Generated {len(recs)} reorder recommendations in {elapsed:.3f} seconds:")
    print(recs[["product_name", "current_stock", "forecast_30_days", "recommended_order", "status"]].head(10))
