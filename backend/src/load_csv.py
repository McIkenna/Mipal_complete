
from postgres import get_db_engine
from sqlalchemy import text
import csv
def insert_csv_to_db(csv_file_path, table_name):
    """
    Reads a CSV file and inserts its data into the specified database table.
    
    :param csv_file_path: Path to the CSV file.
    :param table_name: Name of the database table where data will be inserted.
    """
    try:
        # Get the database engine
        db_engine = get_db_engine()
        
        # Open the CSV file
        with open(csv_file_path, mode='r') as file:
            csv_reader = csv.reader(file)
            headers = next(csv_reader)  # Read the header row
            
            # Prepare the SQL INSERT statement
            placeholders = ", ".join([f":{header}" for header in headers])
            insert_query = f"INSERT INTO {table_name} ({', '.join(headers)}) VALUES ({placeholders})"
            
            # Insert each row into the database
            # with db_engine.connect() as connection:
            #     for row in csv_reader:
            #         data = {headers[i]: row[i] for i in range(len(headers))}
            #         print('data -->', data)
            #         connection.execute(text(insert_query).bindparams(**data))
            with db_engine.begin() as connection:  # Automatically handles transactions
                data_list = []
                for row in csv_reader:
                    if len(row) != len(headers):
                        print(f"Skipping invalid row (length mismatch): {row}")
                        continue
                    data = {headers[i]: row[i] for i in range(len(headers))}
                    data_list.append(data)

                if data_list:
                    connection.execute(text(insert_query), data_list)
        
        print(f"Data from {csv_file_path} has been successfully inserted into {table_name}.")
    except Exception as e:
        print(f"An error occurred: {e}")

# --- To insert CSV files into the database, uncomment the following lines ---
def load_csv_files():
    """
    Load CSV files into the database.
    """
    insert_csv_to_db("./user_data.csv", "users")
    insert_csv_to_db("./inventory.csv", "inventory")
    insert_csv_to_db("./region.csv", "region")
    insert_csv_to_db("./sales_record.csv", "sales_record")
    insert_csv_to_db("./buyer_review.csv", "buyer_review")
    insert_csv_to_db("./customer_search.csv", "customer_search")
