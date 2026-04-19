# Energy Monitor (Django 5 + DRF)

IoT energy monitoring dashboard with REST APIs for NodeMCU/ESP8266 devices and a Bootstrap + Chart.js frontend.

## Features

- Stores voltage readings and automatically calculates current.
- Shows latest voltage and calculated current on a web dashboard.
- Plots recent voltage and current history in a live-updating chart.
- Accepts fan control commands (`on` / `off`) through API.

## Requirements

- Python 3.10+ (recommended)
- `pip`

Dependencies are listed in [`requirements.txt`](requirements.txt):

- Django `>=5.0,<6.0`
- djangorestframework `>=3.14,<4.0`

## Quick start

1. Create and activate a virtual environment.
2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run database migrations:

```powershell
python manage.py migrate
```

4. Start the server:

```powershell
python manage.py runserver
```

5. Open `http://127.0.0.1:8000/`.

## Configuration

Optional environment variables used by `energy_monitor/settings.py`:

- `DJANGO_SECRET_KEY` (default: `change-me-in-production`)
- `DJANGO_DEBUG` (default: `True`)
- `DJANGO_ALLOWED_HOSTS` (default: `*`, comma-separated)

## API

Base URL (local): `http://127.0.0.1:8000`

### `POST /api/energy/`

Creates a new voltage reading. Current is calculated automatically using a fixed `6.8 ohm` resistance.

Request JSON:

```json
{
  "voltage": 230.5
}
```

Success response: `201 Created`

### `GET /api/energy/latest/`

Returns the newest reading.

- If data exists: `200 OK`
- If no data exists: `404 Not Found` with message `"No energy data available."`

### `GET /api/energy/recent/?limit=50`

Returns recent readings (newest first).

- `limit` defaults to `50`
- `limit` is clamped to `1..200`

### `POST /api/control/`

Stores fan state command.

Request JSON:

```json
{
  "fan": "on"
}
```

Valid values: `"on"` or `"off"` (case-insensitive). Invalid values return validation error.

## Dashboard behavior

- Route: `/`
- Polls `latest` and `recent` APIs every 5 seconds.
- Fan buttons call `/api/control/` with `{"fan":"on"}` or `{"fan":"off"}`.

## cURL quick tests

```bash
curl -X POST http://127.0.0.1:8000/api/energy/ \
  -H "Content-Type: application/json" \
  -d "{\"voltage\":230.5}"

curl -X GET http://127.0.0.1:8000/api/energy/latest/

curl -X GET "http://127.0.0.1:8000/api/energy/recent/?limit=20"

curl -X POST http://127.0.0.1:8000/api/control/ \
  -H "Content-Type: application/json" \
  -d "{\"fan\":\"on\"}"
```

## NodeMCU/ESP8266 notes

- Replace server IP with your machine LAN IP, e.g. `http://192.168.1.10:8000`.
- Ensure both device and server are on the same network.
- Keep `Content-Type: application/json` for API requests.
