from sqlalchemy.orm import Session
import models, schemas

# Function to fetch reviews from the database
def get_reviews(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Review).order_by(models.Review.created_at.desc()).offset(skip).limit(limit).all()

# Function to save a new review to the database
def create_review(db: Session, review: schemas.ReviewCreate):
    db_review = models.Review(
        contact_number=review.contact_number,
        user_name=review.user_name,
        product_name=review.product_name,
        product_review=review.product_review
    )
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review