# Fin.AI - Agentic AI Loan Origination System

Fin.AI is an intelligent, high-speed loan origination system designed to process personal loan applications in under 90 seconds. It leverages Agentic AI (using LangChain and Google Gemini Pro) to orchestrate a team of specialized AI agents for sales, verification, underwriting, and sanctioning.

## 🚀 Features

-   **90-Second Approval Process:** streamlined workflow for instant decisions.
-   **Multi-Agent Architecture:**
    -   **Master Agent:** Orchestrates conversation and routing.
    -   **Sales Agent:** Handles product inquiries and engagement.
    -   **Verification Agent:** Performs KYC and identity checks.
    -   **Underwriting Agent:** Assesses credit risk and eligibility.
    -   **Sanction Agent:** Generates documentation and finalizes loans.
-   **Real-time Chat Interface:** React-based conversational UI with streaming responses.
-   **FastAPI Backend:** High-performance async Python backend.

## 🛠️ Tech Stack

-   **Backend:** Python, FastAPI, LangChain, Google Gemini Pro (LLM)
-   **Frontend:** React.js, Vite
-   **Database:** SQLAlchemy (SQLite for dev / PostgreSQL ready)
-   **Tools:** Pydantic, PDFKit (template)

## 📂 Project Structure

```
FinAI/
├── backend/            # FastAPI Application
│   ├── app/
│   │   ├── agents/     # LangChain Agents (Master, Sales, etc.)
│   │   ├── api/        # API Routes
│   │   └── database/   # DB Models & Schemas
│   └── main.py         # App Entry Point
├── frontend/           # React Application
│   ├── src/
│   │   ├── components/ # Chat Interface, Approval Cards
│   │   └── hooks/      # Custom React Hooks
│   └── vite.config.js  # Vite Config
└── README.md
```

## 🏁 Getting Started

### Prerequisites

-   Python 3.9+
-   Node.js 16+
-   Google Gemini API Key

### Backend Setup

1.  Navigate to backend:
    ```bash
    cd backend
    ```
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Set environment variables (create `.env`):
    ```
    GOOGLE_API_KEY=your_api_key_here
    DATABASE_URL=sqlite:///./sql_app.db
    ```
4.  Run server:
    ```bash
    uvicorn main:app --reload
    ```

### Frontend Setup

1.  Navigate to frontend:
    ```bash
    cd frontend
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```
3.  Run development server:
    ```bash
    npm run dev
    ```

## 📄 License

MIT
