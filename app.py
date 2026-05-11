import os
from flask import Flask, jsonify, render_template
import psycopg
from psycopg.rows import dict_row

app = Flask(__name__)


def get_database_url() -> str:
    return os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/postgres")


def get_poll_seconds() -> int:
    try:
        poll_seconds = int(os.getenv("POLL_SECONDS", "5"))
    except ValueError:
        poll_seconds = 5
    return poll_seconds if poll_seconds > 0 else 5


def fetch_positions() -> list[dict]:
    query = """
        SELECT
            instrument_id,
            account,
            exchange,
            asset,
            instrument_type,
            product_group,
            symbol,
            strategy_id,
            trading_group_id,
            buy_qty,
            sell_qty,
            realized,
            unrealized
        FROM public.position
        ORDER BY account, symbol, strategy_id
    """

    with psycopg.connect(get_database_url(), row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            return cur.fetchall()


@app.get("/")
def index():
    return render_template("index.html", poll_seconds=get_poll_seconds())


@app.get("/api/positions")
def api_positions():
    try:
        return jsonify(fetch_positions())
    except Exception:  # noqa: BLE001
        app.logger.exception("Failed to load positions")
        return jsonify({"error": "Failed to load positions from database"}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
