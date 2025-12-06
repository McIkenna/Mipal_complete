from fastapi import FastAPI
from services import get_all_users, get_all_regions, get_all_customer_searches, get_all_sales_records, get_all_buyer_reviews, get_all_inventory
from trend_services import get_buyer_trends_service
from sales_services import get_all_sales_by_name_formatted, top_selling_products_formatted, top_selling_products_by_dates_formatted, filter_sales_by_date_formatted, filter_sales_between_dates_formatted, grouped_sales_by_product_formatted, group_products_with_quantity_and_amount_formatted
from forcast_services import predict_sales_per_product_formatted, top_predicted_sales_formatted
from typing import Optional
from load_csv import load_csv_files
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

load_csv_files()  # Load CSV files into the database

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
    expose_headers=["*"]
)

@app.get("/users")
def get_users():
    return get_all_users()

@app.get("/region")
def read_inventory():
    return get_all_regions()

@app.get("/customer_searches")
def read_customer_searches():
    return get_all_customer_searches()

@app.get("/inventory")
def read_inventory():
    return get_all_inventory()

@app.get("/buyer_reviews")
def read_buyer_reviews():
    return get_all_buyer_reviews()

@app.get("/buyer_trends")
def read_buyer_trends():
    return get_buyer_trends_service()


@app.get("/sales_records")
def read_sales_records():
    return get_all_sales_by_name_formatted()

@app.get("/top_selling_products")
def read_top_selling_products(start_date: Optional[str] = None, end_date: Optional[str] = None):

    if start_date and end_date:
        return top_selling_products_by_dates_formatted(start_date, end_date)
    return top_selling_products_formatted()


@app.get("/filter_sales_by_date")
def read_filter_sales_by_date(start_date: str, end_date: Optional[str] = None):
    if end_date:
        return filter_sales_between_dates_formatted(start_date, end_date)
    return filter_sales_by_date_formatted(start_date)

@app.get("/predict_sales_per_product")
def read_predict_sales_per_product():
    return predict_sales_per_product_formatted()

@app.get("/top_predicted_sales")
def read_top_predicted_sales():
    return top_predicted_sales_formatted()

@app.get("/grouped_sales_by_product")
def read_grouped_sales_by_product():
    return grouped_sales_by_product_formatted()

@app.get("/group_products_with_quantity_and_amount")
def read_group_products_with_quantity_and_amount():
    return group_products_with_quantity_and_amount_formatted()