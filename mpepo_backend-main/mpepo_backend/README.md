# 📦 Mpepo Kitchen POS Backend

A backend system for **Mpepo Kitchen Smart POS**, built with **FastAPI, SQLModel, and PostgreSQL**.  
This backend powers product management, cart processing, and sales recording.

---

## 🚀 Features
- 🔐 Authentication & JWT tokens  
- 📦 Product Management (CRUD)  
- 🛒 Cart & Sales Processing  
- 📊 Reporting (daily sales, VAT, discounts)  
- 🗄 PostgreSQL with Alembic migrations  
- ⚡ Built with FastAPI (async, lightweight, production-ready)  

---

## 🛠 Tech Stack
- Python 3.10+  
- FastAPI  
- SQLModel (SQLAlchemy + Pydantic)  
- PostgreSQL  
- Uvicorn  
- Pytest  

---

## 📂 Project Structure
```bash
backend/
│── app/                  # Core application package
│   ├── __init__.py
│   ├── main.py            # Entry point of the API
│   ├── auth.py            # Authentication logic (JWT/OAuth)
│   ├── crud.py            # Database CRUD operations
│   ├── database.py        # DB connection and session
│   ├── models.py          # SQLAlchemy models
│   ├── schemas.py         # Pydantic schemas
│   ├── create_db.py       # Utility to create DB tables
│   ├── tax_client.py      # External tax/VAT client
│   └── __pycache__/       # Python cache (ignored)
│
│── tests/                 # Unit tests (empty for now)
│── add_sample_data.py     # Script to load sample products
│── add_sample_sales.py    # Script to load sample sales
│── diagnose_products.py   # Script to debug products
│── test_current_sales_format.py  # Test sales format utility
│── requirements.txt       # Python dependencies
```

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/mpepo.git
cd mpepo/backend
```
# 2. Create & activate virtual environment
```bash
python -m venv .venv
source .venv/bin/activate   # On macOS/Linux
.venv\Scripts\activate      # On Windows
```
# 3. Install dependencies
```
pip install -r requirements.txt
```
# 4. Run the app
```
uvicorn app.main:app --reload
```
# 5. (Optional) Run tests
```
pytest
```
By default, the app runs on:
```
👉 http://127.0.0.1:8000
```
📡 API Docs

Once the server is running, visit:

Swagger UI → http://127.0.0.1:8000/docs

ReDoc → http://127.0.0.1:8000/redoc

✅ Notes

Ensure PostgreSQL is running and configured correctly in app/database.py.

Do not commit your virtual environment. Add this .gitignore:
```
# Python
__pycache__/
*.pyc
*.pyo
*.pyd

# Virtual environments
.venv/
venv/

# IDE settings
.vscode/
.idea/
```
