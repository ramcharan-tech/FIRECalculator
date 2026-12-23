"""Local SQLite persistence for spending categories and financial goals."""

from __future__ import annotations

import sqlite3
import json
from contextlib import closing
from pathlib import Path
from typing import Any


DATABASE_PATH = Path(__file__).resolve().parent.parent / ".firecalc.sqlite3"


def _connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH, timeout=5)
    connection.row_factory = sqlite3.Row
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sort_order INTEGER NOT NULL,
            category TEXT NOT NULL,
            amount INTEGER NOT NULL CHECK (amount >= 0),
            frequency TEXT NOT NULL,
            essential INTEGER NOT NULL,
            annual_inflation REAL NOT NULL,
            replacement_years INTEGER
        )
        """
    )
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sort_order INTEGER NOT NULL,
            payload TEXT NOT NULL
        )
        """
    )
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS life_phase_config (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            payload TEXT NOT NULL
        )
        """
    )
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL DEFAULT '',
            content TEXT NOT NULL DEFAULT '',
            color TEXT NOT NULL DEFAULT '#ffffff',
            pinned INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL DEFAULT (datetime('now','localtime')),
            updated_at TEXT NOT NULL DEFAULT (datetime('now','localtime'))
        )
        """
    )
    return connection


def load_expenses() -> list[dict[str, Any]]:
    with closing(_connect()) as connection, connection:
        rows = connection.execute(
            "SELECT category, amount, frequency, essential, annual_inflation, replacement_years "
            "FROM expenses ORDER BY sort_order, id"
        ).fetchall()
    return [
        {
            "category": row["category"],
            "amount": row["amount"],
            "frequency": row["frequency"],
            "essential": bool(row["essential"]),
            "annual_inflation": row["annual_inflation"],
            "replacement_years": row["replacement_years"] or (1 if row["frequency"] == "one-time" else None),
        }
        for row in rows
    ]


def save_expenses(expenses: list[dict[str, Any]]) -> None:
    """Replace the saved expense snapshot atomically."""
    with closing(_connect()) as connection, connection:
        connection.execute("DELETE FROM expenses")
        connection.executemany(
            """
            INSERT INTO expenses (
                sort_order, category, amount, frequency, essential, annual_inflation, replacement_years
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    index,
                    item["category"],
                    int(round(item["amount"])),
                    item["frequency"],
                    int(item["essential"]),
                    float(item.get("annual_inflation", 0.06)),
                    item.get("replacement_years") or (1 if item["frequency"] == "one-time" else None),
                )
                for index, item in enumerate(expenses)
            ],
        )


def load_goals() -> list[dict[str, Any]]:
    with closing(_connect()) as connection, connection:
        rows = connection.execute("SELECT payload FROM goals ORDER BY sort_order, id").fetchall()
    return [json.loads(row["payload"]) for row in rows]


def save_goals(goals: list[dict[str, Any]]) -> None:
    """Replace the saved goal snapshot atomically."""
    with closing(_connect()) as connection, connection:
        connection.execute("DELETE FROM goals")
        connection.executemany(
            "INSERT INTO goals (sort_order, payload) VALUES (?, ?)",
            [(index, json.dumps(goal, ensure_ascii=False)) for index, goal in enumerate(goals)],
        )


def load_life_phase_config() -> dict[str, Any] | None:
    """Load saved life-phase configuration from SQLite, or None if not saved yet."""
    with closing(_connect()) as connection, connection:
        row = connection.execute("SELECT payload FROM life_phase_config WHERE id = 1").fetchone()
    if row is None:
        return None
    data = json.loads(row["payload"])
    return data if isinstance(data, dict) else None


def save_life_phase_config(config: dict[str, Any]) -> None:
    """Persist life-phase configuration atomically."""
    payload = json.dumps(config, ensure_ascii=False)
    with closing(_connect()) as connection, connection:
        connection.execute(
            """
            INSERT INTO life_phase_config (id, payload) VALUES (1, ?)
            ON CONFLICT(id) DO UPDATE SET payload = excluded.payload
            """,
            (payload,),
        )


# ---------------------------------------------------------------------------
# Notes persistence
# ---------------------------------------------------------------------------

def load_notes() -> list[dict[str, Any]]:
    """Return all notes ordered: pinned first, then by most recently updated."""
    with closing(_connect()) as connection, connection:
        rows = connection.execute(
            "SELECT id, title, content, color, pinned, created_at, updated_at "
            "FROM notes ORDER BY pinned DESC, updated_at DESC"
        ).fetchall()
    return [
        {
            "id": row["id"],
            "title": row["title"],
            "content": row["content"],
            "color": row["color"],
            "pinned": bool(row["pinned"]),
            "created_at": row["created_at"],
            "updated_at": row["updated_at"],
        }
        for row in rows
    ]


def create_note(title: str, content: str, color: str = "#ffffff", pinned: bool = False) -> int:
    """Insert a new note and return its id."""
    with closing(_connect()) as connection, connection:
        cursor = connection.execute(
            "INSERT INTO notes (title, content, color, pinned) VALUES (?, ?, ?, ?)",
            (title.strip(), content, color, int(pinned)),
        )
        return cursor.lastrowid  # type: ignore[return-value]


def update_note(note_id: int, title: str, content: str, color: str, pinned: bool) -> None:
    """Update an existing note by id."""
    with closing(_connect()) as connection, connection:
        connection.execute(
            """
            UPDATE notes
            SET title = ?, content = ?, color = ?, pinned = ?,
                updated_at = datetime('now','localtime')
            WHERE id = ?
            """,
            (title.strip(), content, color, int(pinned), note_id),
        )


def delete_note(note_id: int) -> None:
    """Delete a note by id."""
    with closing(_connect()) as connection, connection:
        connection.execute("DELETE FROM notes WHERE id = ?", (note_id,))
