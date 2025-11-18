# WhatsApp Product Review Collector

This is a full-stack application designed to collect structured product reviews from users via a conversational flow over WhatsApp. The reviews are stored in a PostgreSQL (or SQLite) database and displayed in real-time on a React-based web dashboard.

## 🚀 Key Features

- **WhatsApp Integration:** Uses Twilio's WhatsApp Sandbox and a FastAPI webhook to manage conversations.
- **Conversational Flow:** Guides the user through collecting Product Name, User Name, and the Review itself.
- **Persistent Storage:** Data is stored in a database (SQLAlchemy/Postgres/SQLite).
- **Real-time Dashboard:** A React frontend fetches and displays reviews instantly via a dedicated API endpoint.

## 📂 Project Structure

```
whatsapp-review-collector/
├── backend/                  # FastAPI Application
│   ├── .env                  # Configuration (Database URL, Twilio Keys)
│   ├── main.py               # Core application, API routes, and Twilio webhook logic
│   ├── models.py             # SQLAlchemy ORM models (Review table)
│   ├── schemas.py            # Pydantic data validation schemas
│   ├── crud.py               # Database (CRUD) operations
│   └── database.py           # Database connection setup
└── frontend/                 # React Application (Vite)
    └── src/
        └── App.jsx           # Main component (fetches data and renders dashboard)
```

## 🛠 How to Run the Application

### Prerequisites

You must have the following installed:

- Python 3.8+ and Node.js/npm
- Twilio Account (with WhatsApp Sandbox access)
- Ngrok (or a similar tunneling tool)

### Step 1: Backend Setup (FastAPI)

1. Navigate into the backend directory:
   ```bash
   cd backend
   ```

2. Install the required Python packages (ensure you are in a virtual environment):
   ```bash
   pip install fastapi uvicorn sqlalchemy psycopg2-binary python-dotenv twilio python-multipart
   ```

3. Configure Database:
   Open the `.env` file and set your `DATABASE_URL`. The code defaults to SQLite for easy local testing:
   ```
   DATABASE_URL=sqlite:///./reviews.db
   # If using PostgreSQL: DATABASE_URL=postgresql://user:password@localhost/reviews_db
   ```

4. Run the Backend Server:
   ```bash
   uvicorn main:app --reload
   ```

   The API will now be accessible at `http://localhost:8000`.

### Step 2: Frontend Setup (React)

1. Navigate into the frontend directory:
   ```bash
   cd ../frontend
   ```

2. Install Node dependencies:
   ```bash
   npm install
   ```

3. Run the Frontend:
   ```bash
   npm run dev
   ```

   The dashboard will open, typically at `http://localhost:5173`.

### Step 3: Connect Twilio and WhatsApp (The Tunnel)

Since your backend is running locally, the Twilio cloud needs a way to send messages to it.

1. Run Ngrok: Open a third, separate terminal window and expose your FastAPI port:
   ```bash
   ngrok http 8000
   ```

2. Copy the Public URL: Ngrok will provide a public HTTPS URL (e.g., `https://abcdef12345.ngrok-free.app`). Copy this URL.

3. Configure Twilio Webhook:
   - Go to your Twilio Console's [WhatsApp Sandbox Settings].
   - Find the field labeled "When a message comes in".
   - Paste the Ngrok URL and append the webhook path: `/whatsapp`
     Example: `https://abcdef12345.ngrok-free.app/whatsapp`
   - Click Save.

### Step 4: Testing the Conversation Flow

The system is now fully operational.

1. **Join Sandbox:** On your smartphone, send the "join code" (found on the Twilio Sandbox page) to the provided Twilio WhatsApp number.
2. **Start Review:** Send the message `Hi` to the same number.
3. **Follow the Conversation Prompts:** Provide the Product Name, User Name, and Review.
4. **View the Review:** Once the conversation is completed, the review will be saved to the database, and you will see it instantly reflected on the React Dashboard (`http://localhost:5173`).