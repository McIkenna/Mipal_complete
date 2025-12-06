from pydantic import BaseModel
from typing import List, Optional
from datetime import date

# Base Schemas

class UserBase(BaseModel):
    id: int
    name: str
    email: str
    role: str

class InventoryBase(BaseModel):
    id: int
    product_name: str
    quantity: int
    price: float

class RegionBase(BaseModel):
    id: int
    name: str

class SalesRecordBase(BaseModel):
    id: int
    sale_date: date
    amount: float
    quantity_sold: int

class BuyerReviewBase(BaseModel):
    id: int
    rating: int
    review_text: str
    review_date: date

class CustomerSearchBase(BaseModel):
    id: int
    search_query: str
    results_count: int
    search_timestamp: date

# Schemas with Relationships

class SalesRecord(SalesRecordBase):
    user_id: int
    product_id: int
    region_id: int

class BuyerReview(BuyerReviewBase):
    user_id: int
    product_id: int

class CustomerSearch(CustomerSearchBase):
    user_id: int

# Nested/Read Schemas

class SalesRecordRead(SalesRecordBase):
    user: UserBase
    product: InventoryBase
    region: RegionBase

class BuyerReviewRead(BuyerReviewBase):
    user: UserBase
    product: InventoryBase

class CustomerSearchRead(CustomerSearchBase):
    user: UserBase

class UserRead(UserBase):
    sales_records: List[SalesRecordBase] = []
    buyer_reviews: List[BuyerReviewBase] = []
    customer_searches: List[CustomerSearchBase] = []

class InventoryRead(InventoryBase):
    sales_records: List[SalesRecordBase] = []
    buyer_reviews: List[BuyerReviewBase] = []

class RegionRead(RegionBase):
    sales_records: List[SalesRecordBase] = []
