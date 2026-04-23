# ⚡ FastAPI REST API Starter

A clean, minimal **Python + FastAPI** REST API starter template — ready to extend with your own routes, controllers, and database.

## 🗂 Project Structure

```
fastapi-starter/
├── app/
│   ├── main.py              # FastAPI app factory
│   ├── config.py            # Settings via pydantic-settings
│   ├── routes/
│   │   ├── health.py        # Health check endpoint
│   │   └── items.py         # Example CRUD routes
│   ├── controllers/
│   │   └── items.py         # Business logic / data access
│   └── schemas/
│       └── item.py          # Pydantic request/response models
├── main.py                  # Entry point (uvicorn)
├── requirements.txt
├── Dockerfile
├── .env.example
└── README.md
```

## ⚡ Quick Start

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set up environment
cp .env.example .env

# 4. Run the dev server
python main.py
```

Server runs at **http://localhost:8000**
Interactive docs at **http://localhost:8000/docs**

## 🔌 API Endpoints

### Health
| Method | Path      | Description  |
|--------|-----------|--------------|
| GET    | `/health` | Health check |

### Items (example CRUD resource)
| Method | Path              | Description    |
|--------|-------------------|----------------|
| GET    | `/api/items`      | List all items |
| GET    | `/api/items/{id}` | Get one item   |
| POST   | `/api/items`      | Create item    |
| PUT    | `/api/items/{id}` | Update item    |
| DELETE | `/api/items/{id}` | Delete item    |

### Example curl requests

```bash
# Health check
curl http://localhost:8000/health

# List items
curl http://localhost:8000/api/items

# Get one
curl http://localhost:8000/api/items/1

# Create
curl -X POST http://localhost:8000/api/items \
  -H "Content-Type: application/json" \
  -d '{"name": "Widget C", "price": 29.99, "description": "A new widget"}'

# Update
curl -X PUT http://localhost:8000/api/items/1 \
  -H "Content-Type: application/json" \
  -d '{"price": 12.99}'

# Delete
curl -X DELETE http://localhost:8000/api/items/1
```

## 🐳 Docker

```bash
docker build -t fastapi-starter .
docker run -p 8000:8000 fastapi-starter
```

## 🛠 Adding a New Resource

1. Add Pydantic schemas in `app/schemas/myresource.py`
2. Add business logic in `app/controllers/myresource.py`
3. Add routes in `app/routes/myresource.py`
4. Register the router in `app/main.py`:
   ```python
   from app.routes import myresource
   app.include_router(myresource.router, prefix="/api/myresource", tags=["MyResource"])
   ```

## 📦 Dependencies

| Package           | Purpose                            |
|-------------------|------------------------------------|
| fastapi           | Web framework                      |
| uvicorn           | ASGI server                        |
| pydantic          | Data validation & serialization    |
| pydantic-settings | Settings management via .env       |
| python-dotenv     | .env file loading                  |
