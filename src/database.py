"""SQLite persistence for anonymised prediction history."""
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from src.config import DB_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS prediction_history (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  created_at TEXT NOT NULL,
  input_features_json TEXT NOT NULL,
  predicted_class TEXT NOT NULL,
  probability_score REAL NOT NULL CHECK(probability_score >= 0 AND probability_score <= 1),
  risk_band TEXT NOT NULL,
  model_name TEXT NOT NULL
);
"""


def initialize_database(path: Path = DB_PATH) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(path) as conn:
        conn.executescript(SCHEMA)


def save_prediction(payload: dict, result: dict, path: Path = DB_PATH) -> int:
    initialize_database(path)
    # Only model features are saved. No customer ID or direct personal identifiers are collected.
    values = {k: payload[k] for k in sorted(payload)}
    with sqlite3.connect(path) as conn:
        cursor = conn.execute(
            "INSERT INTO prediction_history "
            "(created_at, input_features_json, predicted_class, probability_score, risk_band, model_name) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (datetime.now(timezone.utc).isoformat(timespec="seconds"), json.dumps(values),
             result["predicted_class"], float(result["probability_score"]),
             result["risk_band"], result["model_name"]),
        )
        return int(cursor.lastrowid)


def get_prediction_history(limit: int = 100, path: Path = DB_PATH) -> list[dict]:
    initialize_database(path)
    with sqlite3.connect(path) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT id, created_at, predicted_class, probability_score, risk_band, model_name "
            "FROM prediction_history ORDER BY id DESC LIMIT ?", (max(1, min(int(limit), 1000)),)
        ).fetchall()
    return [dict(row) for row in rows]
