# Flask REST API Versioning and Error Handling

Two Flask blueprints expose the same read-only items resource. V1 returns basic item data; V2 adds price (INR), version metadata and a list count. Data is stored in memory; no database is required.

## Run locally (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m flask --app wsgi run
```

## Run tests

```sh
python -m pytest -q
```

## Docker Compose

```sh
docker compose up --build -d
curl http://localhost:5000/api/v1/items
curl http://localhost:5000/api/v2/items
curl -i http://localhost:5000/api/v2/items/99
docker compose run --rm api python -m pytest -q
docker compose down
```

On Windows PowerShell use `curl.exe` instead of `curl` if needed.

## Endpoints

| Method | Path | Result |
|---|---|---|
| GET | /api/v1/items | Basic list |
| GET | /api/v1/items/1 | Basic item |
| GET | /api/v2/items | Enhanced list |
| GET | /api/v2/items/1 | Enhanced item |
| GET | /api/v2/items/99 | JSON 404 |
| POST | /api/v1/items | JSON 405 |

All HTTP errors use `{"error":{"code":404,"message":"Item not found"}}` (example). Unexpected errors return a generic 500 message. HTTP headers such as Allow are preserved.
