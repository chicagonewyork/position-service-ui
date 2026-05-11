# position-service-ui

Minimal Flask UI for viewing rows from `public.position`.

## Run

```bash
pip install -r requirements.txt
export DATABASE_URL='postgresql://<user>:<password>@<host>:<port>/<db>'
export POLL_SECONDS=5
python app.py
```

Open http://localhost:5000

The page uses jQuery to poll `/api/positions` every `POLL_SECONDS` seconds and refresh the table.
