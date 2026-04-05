# Flagman Company API

Clean FastAPI API for:

1. owner
2. business
3. enterprise
4. menu item

## Run locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Run in Docker

```bash
docker compose up --build
```

## Database

Default SQLite path:

```text
sqlite:///./app.db
```

In Docker Compose it is set to:

```text
sqlite:///./data/flagman.db
```

## Main endpoints

- `POST /api/v1/owners`
- `GET /api/v1/owners`
- `GET /api/v1/owners/{owner_id}`
- `PATCH /api/v1/owners/{owner_id}`
- `DELETE /api/v1/owners/{owner_id}`
- `GET /api/v1/owners/{owner_id}/full`

- `POST /api/v1/owners/{owner_id}/businesses`
- `GET /api/v1/businesses/{business_id}`
- `GET /api/v1/owners/{owner_id}/businesses`
- `PATCH /api/v1/businesses/{business_id}`
- `DELETE /api/v1/businesses/{business_id}`
- `GET /api/v1/businesses/{business_id}/full`

- `POST /api/v1/businesses/{business_id}/enterprises`
- `GET /api/v1/enterprises/{enterprise_id}`
- `GET /api/v1/businesses/{business_id}/enterprises`
- `PATCH /api/v1/enterprises/{enterprise_id}`
- `DELETE /api/v1/enterprises/{enterprise_id}`
- `GET /api/v1/enterprises/{enterprise_id}/full`

- `POST /api/v1/enterprises/{enterprise_id}/menu-items`
- `GET /api/v1/menu-items/{menu_item_id}`
- `GET /api/v1/enterprises/{enterprise_id}/menu-items`
- `PATCH /api/v1/menu-items/{menu_item_id}`
- `DELETE /api/v1/menu-items/{menu_item_id}`
