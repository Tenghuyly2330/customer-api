# Customer API

Small static-data REST API built with **FastAPI** and **Docker**.

## Run Locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open Swagger UI at `http://127.0.0.1:8000/docs`.

## Run with Docker

```bash
docker compose up --build
```

## Endpoints

- `GET /health` — Health check
- `GET /customers` — List static customers
- `GET /customers/{customer_id}` — Get a customer by ID

## Tests

```bash
pytest -v
```
