from fastapi import FastAPI, Depends, Form, Response
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from twilio.twiml.messaging_response import MessagingResponse
import models, database, schemas, crud

# 1. Create Database Tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

# 2. CORS Middleware (Allow Frontend to talk to Backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for dev; restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 3. DB Dependency
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 4. In-Memory Conversation State
# Format: { "+14151234567": { "step": 1, "data": {...} } }
conversation_state = {}

@app.post("/whatsapp")
async def handle_whatsapp_message(
    From: str = Form(...), 
    Body: str = Form(...), 
    db: Session = Depends(get_db)
):
    """
    Webhook for Twilio. Receives form data, updates state, and returns XML.
    """
    response = MessagingResponse()
    sender = From
    message = Body.strip()

    # Initialize state for new users
    if sender not in conversation_state:
        conversation_state[sender] = {"step": 0, "data": {}}

    state = conversation_state[sender]
    step = state["step"]

    # -- State Machine Logic --
    if step == 0:
        response.message("Hi! Which product is this review for?")
        state["step"] = 1

    elif step == 1:
        state["data"]["product_name"] = message
        response.message("Got it. What is your name?")
        state["step"] = 2

    elif step == 2:
        state["data"]["user_name"] = message
        product = state["data"]["product_name"]
        response.message(f"Thanks {message}. Please write your review for {product}.")
        state["step"] = 3

    elif step == 3:
        state["data"]["product_review"] = message
        
        # Save to Database
        review_data = schemas.ReviewCreate(
            contact_number=sender,
            user_name=state["data"]["user_name"],
            product_name=state["data"]["product_name"],
            product_review=state["data"]["product_review"]
        )
        crud.create_review(db, review_data)
        
        # Reset state and confirm
        conversation_state.pop(sender)
        response.message("Thank you! Your review has been recorded. Send 'Hi' to start over.")

    # Return raw XML response for Twilio
    return Response(content=str(response), media_type="application/xml")

@app.get("/api/reviews", response_model=list[schemas.Review])
def read_reviews(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    API endpoint for React Frontend
    """
    return crud.get_reviews(db, skip=skip, limit=limit)