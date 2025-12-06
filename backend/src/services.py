from postgres import Session, get_db_engine
from models import User, Region, CustomerSearch, SalesRecord, Inventory, BuyerReview

def get_all_users():
    """
    Retrieve all users from the PostgreSQL database.
    :return: List of User objects.
    """
    session = Session()

    try:
        # Query all users
        users = session.query(User).all()
        print(f"Retrieved {len(users)} users from the database.")
        return users
    except Exception as e:
        print(f"Error retrieving users: {e}")
        return []
    finally:
        # Close the session
        session.close()

def get_all_regions():
    """
    Retrieve all regions from the PostgreSQL database.
    :return: List of Region objects.
    """
    session = Session()

    try:
        # Query all regions
        regions = session.query(Region).all()
        print(f"Retrieved {len(regions)} regions from the database.")
        return regions
    except Exception as e:
        print(f"Error retrieving regions: {e}")
        return []
    finally:
        # Close the session
        session.close()

def get_all_customer_searches():
    """
    Retrieve all customer searches from the PostgreSQL database.
    :return: List of CustomerSearch objects.
    """
    session = Session()

    try:
        # Query all customer searches
        customer_searches = session.query(CustomerSearch).all()
        print(f"Retrieved {len(customer_searches)} customer searches from the database.")
        return customer_searches
    except Exception as e:
        print(f"Error retrieving customer searches: {e}")
        return []
    finally:
        # Close the session
        session.close()
        
def get_all_sales_records():
    """
    Retrieve all sales records from the PostgreSQL database.
    :return: List of SalesRecord objects.
    """
    session = Session()

    try:
        # Query all sales records
        sales_records = session.query(SalesRecord).all()
        print(f"Retrieved {len(sales_records)} sales records from the database.")
        return sales_records
    except Exception as e:
        print(f"Error retrieving sales records: {e}")
        return []
    finally:
        # Close the session
        session.close()

def get_all_inventory():
    """
    Retrieve all inventory items from the PostgreSQL database.
    :return: List of Inventory objects.
    """
    session = Session()

    try:
        # Query all inventory items
        inventory_items = session.query(Inventory).all()
        print(f"Retrieved {len(inventory_items)} inventory items from the database.")
        return inventory_items
    except Exception as e:
        print(f"Error retrieving inventory items: {e}")
        return []
    finally:
        # Close the session
        session.close()

def get_all_buyer_reviews():
    """
    Retrieve all buyer reviews from the PostgreSQL database.
    :return: List of BuyerReview objects.
    """
    session = Session()

    try:
        # Query all buyer reviews
        buyer_reviews = session.query(BuyerReview).all()
        print(f"Retrieved {len(buyer_reviews)} buyer reviews from the database.")
        return buyer_reviews
    except Exception as e:
        print(f"Error retrieving buyer reviews: {e}")
        return []
    finally:
        # Close the session
        session.close()
