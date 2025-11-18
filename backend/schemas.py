from pydantic import BaseModel
from datetime import datetime

# Base schema for input data (creating a review)
class ReviewCreate(BaseModel):
    contact_number: str
    user_name: str
    product_name: str
    product_review: str

# Schema for reading data (includes ID and timestamp from DB)
class Review(ReviewCreate):
    id: int
    created_at: datetime

    class Config:
        # Allows Pydantic to read data from SQLAlchemy models
        from_attributes = True