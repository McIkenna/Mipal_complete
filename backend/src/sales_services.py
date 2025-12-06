import pandas as pd
from services import get_all_sales_records, get_all_inventory, get_all_regions, get_all_users

def processed_sales_data():
    sales_data = get_all_sales_records()
    
    # Convert the list of objects to a DataFrame
    sales_data_df = pd.DataFrame([cs.__dict__ for cs in sales_data if hasattr(cs, '__dict__')])
    
    # Drop unnecessary SQLAlchemy internal column if it exists
    sales_data_df.drop('_sa_instance_state', axis=1, inplace=True, errors='ignore')
    return sales_data_df

def processed_inventory_data():
    inventory_data = get_all_inventory()
    
    # Convert the list of objects to a DataFrame
    inventory_data_df = pd.DataFrame([cs.__dict__ for cs in inventory_data if hasattr(cs, '__dict__')])
    
    # Drop unnecessary SQLAlchemy internal column if it exists
    inventory_data_df.drop('_sa_instance_state', axis=1, inplace=True, errors='ignore')
    return inventory_data_df

def processed_region_data():
    region_data = get_all_regions()
    
    # Convert the list of objects to a DataFrame
    region_data_df = pd.DataFrame([cs.__dict__ for cs in region_data if hasattr(cs, '__dict__')])
    
    # Drop unnecessary SQLAlchemy internal column if it exists
    region_data_df.drop('_sa_instance_state', axis=1, inplace=True, errors='ignore')
    return region_data_df

def processed_user_data():
    user_data = get_all_users()
    
    # Convert the list of objects to a DataFrame
    user_data_df = pd.DataFrame([cs.__dict__ for cs in user_data if hasattr(cs, '__dict__')])
    
    # Drop unnecessary SQLAlchemy internal column if it exists
    user_data_df.drop('_sa_instance_state', axis=1, inplace=True, errors='ignore')
    return user_data_df

def get_all_sales_with_name():
    sales_data = processed_sales_data()
    inventory_data = processed_inventory_data()
    region_data = processed_region_data()
    user_data = processed_user_data()
    
    # Merge sales_data with inventory_data to get product names
    all_sales_with_name = sales_data.merge(
        inventory_data[['id', 'product_name']], 
        left_on='product_id', 
        right_on='id', 
        how='left', 
        suffixes=('', '_inventory')
    ).drop(columns=['id_inventory'])  # Drop the duplicate 'id' column from inventory_data
    
    # Merge with region_data to get region names
    all_sales_with_name = all_sales_with_name.merge(
        region_data[['id', 'name']], 
        left_on='region_id', 
        right_on='id', 
        how='left', 
        suffixes=('', '_region')
    ).rename(columns={'name': 'region'}).drop(columns=['id_region'])  # Drop the duplicate 'id' column from region_data
    
    # Merge with user_data to get user name and email
    all_sales_with_name = all_sales_with_name.merge(
        user_data[['id', 'name', 'email']], 
        left_on='user_id', 
        right_on='id', 
        how='left', 
        suffixes=('', '_user')
    ).drop(columns=['id_user']) 
    # print("All products with names, regions, and user details:")
    return all_sales_with_name

#work on this later

def filter_sales_by_date(date):
    sales_data_df = get_all_sales_with_name()
    
    # Ensure the 'date' column is in datetime format
    sales_data_df['sale_date'] = pd.to_datetime(sales_data_df['sale_date'])
    print("Columns in sales_data_df:", sales_data_df['sale_date'])
    # Filter the sales records based on the given date
    filtered_sales = sales_data_df[sales_data_df['sale_date'] == pd.to_datetime(date)]
    
    # print(f"Filtered sales records for date {date}:")
    # print(filtered_sales)
    
    return filtered_sales



def filter_sales_between_dates(start_date, end_date):
    
    sales_data_df = get_all_sales_with_name()
    # Ensure the 'date' column is in datetime format
    sales_data_df['sale_date'] = pd.to_datetime(sales_data_df['sale_date'])
    
    # Convert start and end dates to datetime
    start_date = pd.to_datetime(start_date)
    end_date = pd.to_datetime(end_date)
    
    # Filter the sales records between start_date and end_date (inclusive)
    filtered_sales = sales_data_df[(sales_data_df['sale_date'] >= start_date) & (sales_data_df['sale_date'] <= end_date)]
    
    # print(f"Filtered sales records from {start_date.date()} to {end_date.date()}:")
    # print(filtered_sales)
    # print(len(filtered_sales))
    return filtered_sales

def top_selling_products():
    sales_data = processed_sales_data()
    inventory_data = processed_inventory_data()
    
    # Group by product_id and sum the quantity_sold
    top_selling = sales_data.groupby('product_id')['quantity_sold'].sum().reset_index()
    
    # Sort by quantity_sold in descending order
    top_selling = top_selling.sort_values(by='quantity_sold', ascending=False)
    
    # Get the top 10 selling products
    top_selling = top_selling.head(10)
    
    # Merge with inventory_data to get the product name
    top_selling = top_selling.merge(inventory_data[['id', 'product_name', 'price']], left_on='product_id', right_on='id', how='left')
    
    # Drop the redundant 'id' column from the merge
    top_selling = top_selling.drop(columns=['id'])
    
    # print("Top selling products with names:")
    # print(top_selling)
    
    return top_selling

def top_selling_products_by_dates(start_date, end_date):
    sales_data = filter_sales_between_dates(start_date, end_date)
    inventory_data = processed_inventory_data()
    
    # Group by product_id and sum the quantity_sold
    top_selling = sales_data.groupby('product_id')['quantity_sold'].sum().reset_index()
    
    # Sort by quantity_sold in descending order
    top_selling = top_selling.sort_values(by='quantity_sold', ascending=False)
    
    # Get the top 10 selling products
    top_selling = top_selling.head(10)
    top_selling = top_selling.merge(inventory_data[['id', 'product_name']], left_on='product_id', right_on='id', how='left')
    top_selling = top_selling.drop(columns=['id'])
    
    return top_selling

def get_grouped_sales_by_product():
    sales_data = processed_sales_data()
    inventory_data = processed_inventory_data()
    
    # Group by product_id and sum the quantity_sold
    grouped_sales = sales_data.groupby('product_id')['quantity_sold'].sum().reset_index()
    
    # Merge with inventory_data to get the product name
    grouped_sales = grouped_sales.merge(inventory_data[['id', 'product_name']], left_on='product_id', right_on='id', how='left')
    
    # Drop the redundant 'id' column from the merge
    grouped_sales = grouped_sales.drop(columns=['id'])
    
    return grouped_sales

def group_products_with_quantity_and_amount():
    """
    Groups products by their total quantity sold and total amount.
    """
    sales_data = processed_sales_data()
    inventory_data = processed_inventory_data()

    # Group by product_id and calculate total quantity sold and total amount
    grouped_sales = sales_data.groupby('product_id').agg(
        total_quantity_sold=pd.NamedAgg(column='quantity_sold', aggfunc='sum'),
        total_amount=pd.NamedAgg(column='amount', aggfunc='sum')
    ).reset_index()

    # Merge with inventory_data to get product names and other details
    grouped_sales = grouped_sales.merge(
        inventory_data[['id', 'product_name', 'price']],
        left_on='product_id',
        right_on='id',
        how='left'
    )

    # Drop the redundant 'id' column from the merge
    grouped_sales = grouped_sales.drop(columns=['id'])

    return grouped_sales
#This function is used to format the data for the frontend
# It converts the DataFrame to a list of dictionaries
# and returns it in a format that can be easily consumed by the frontend
def get_all_sales_by_name_formatted():
    sales_data = get_all_sales_with_name()
    sales_data_list = sales_data.to_dict(orient='records')
    return sales_data_list

def filter_sales_by_date_formatted(date):
    sales_data = filter_sales_by_date(date)
    sales_data_list = sales_data.to_dict(orient='records')
    
    return sales_data_list
def filter_sales_between_dates_formatted(start_date, end_date): 
    sales_data = filter_sales_between_dates(start_date, end_date)
    sales_data_list = sales_data.to_dict(orient='records')
    return sales_data_list

def top_selling_products_formatted():
    sales_data = top_selling_products()
    sales_data_list = sales_data.to_dict(orient='records')
    
    return sales_data_list

def top_selling_products_by_dates_formatted(start_date, end_date):
    sales_data = top_selling_products_by_dates(start_date, end_date)
    sales_data_list = sales_data.to_dict(orient='records')
    return sales_data_list

def grouped_sales_by_product_formatted():
    sales_data = get_grouped_sales_by_product()
    sales_data_list = sales_data.to_dict(orient='records')
    
    return sales_data_list

def group_products_with_quantity_and_amount_formatted():
    sales_data = group_products_with_quantity_and_amount()
    sales_data_list = sales_data.to_dict(orient='records')
    
    return sales_data_list
# filter_sales_by_date('2023-12-02')
# get_sales_between_dates('2023-12-02', '2024-04-15')
# top_selling_products()
# top_selling_products_by_dates('2023-12-02', '2024-04-15')

# get_all_sales_with_name()