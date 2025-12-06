from sqlalchemy import text, create_engine
import csv
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
def get_db_engine():
    """
    Create a SQLAlchemy engine for the PostgreSQL database.
    """
    # Replace with your actual database connection string
    db_url = "postgresql://{}:{}@{}/{}".format(
        "mipal_tech",  # Replace with your database username
        "mipal_tech",  # Replace with your database password
        "localhost:5432",  # Replace with your database host and port
        "mipal_db"  # Replace with your database name
    )
    engine = create_engine(db_url)
    return engine

while True:
    # Keep the connection alive
    try:
        db_engine = get_db_engine().connect()
        if db_engine:
            print("Connected to the database.")
            # Optionally, you could add a sleep here before retrying
            break
        else:
            print("Failed to connect to the database.")
            # Optionally, you could add a sleep here before retrying
    except Exception as e:
        print(f"Error connecting to database: {e}")
        # Optionally, you could add a sleep here before retrying
        continue

Base = declarative_base()
Session = sessionmaker(bind=db_engine)