from sqlalchemy import Column, Integer, String, DateTime
from database import Base
import datetime

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    contact_number = Column(String, index=True)
    user_name = Column(String)
    product_name = Column(String)
    product_review = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)