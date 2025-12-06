from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from postgres import Base, Session
# from pydantic import BaseModel, Field

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    role = Column(String, nullable=False)


class Region(Base):
    __tablename__ = "region"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

class CustomerSearch(Base):
    __tablename__ = "customer_search"
    id = Column(Integer, primary_key=True)
    search_timestamp = Column(DateTime, default=func.now())
    search_query = Column(String, nullable=False)
    results_count = Column(Integer)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # region_id = Column(Integer, ForeignKey("region.id"), nullable=False)
    # user = relationship("User", back_populates="customer_searches")
    # region = relationship("Region", back_populates="customer_searches")

class SalesRecord(Base):
    __tablename__ = "sales_record"
    id = Column(Integer, primary_key=True)
    sale_date = Column(DateTime, default=func.now())
    amount = Column(Integer, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("inventory.id"), nullable=False)
    region_id = Column(Integer, ForeignKey("region.id"), nullable=False)
    quantity_sold = Column(Integer, nullable=False)
    # user = relationship("User", back_populates="sales_records")
    # product = relationship("Inventory", back_populates="sales_records")
    # region = relationship("Region", back_populates="sales_records")

class Inventory(Base):
    __tablename__ = "inventory"
    id = Column(Integer, primary_key=True)
    product_name = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)


class BuyerReview(Base):
    __tablename__ = "buyer_review"
    id = Column(Integer, primary_key=True)
    rating = Column(Integer, nullable=False)    
    review_text = Column(String, nullable=False)
    review_date = Column(DateTime, default=func.now())
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("inventory.id"), nullable=False)
    # user = relationship("User", back_populates="buyer_reviews")
    # product = relationship("Inventory", back_populates="buyer_reviews")

