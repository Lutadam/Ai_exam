"""Shared connection/cursor lifecycle for db/services/*.py.

Every service function used to repeat:
    conn = get_connection()
    cursor = conn.cursor(...)
    ...
    conn.close()
often without a try/finally, so an exception mid-query leaked the
connection. These helpers own that lifecycle in one place.
"""
from contextlib import contextmanager
from typing import Any, Iterable, Optional

from db.mysql_connect import get_connection


class DatabaseConnectionError(RuntimeError):
    """Raised when a MySQL connection cannot be established."""


@contextmanager
def get_cursor(dictionary: bool = False, commit: bool = False):
    """Yields a cursor for one or more statements against a single connection.

    Commits once (if requested) after the block succeeds, and always closes
    the cursor and connection - including when the block raises.
    """
    conn = get_connection()
    if not conn:
        raise DatabaseConnectionError("Could not connect to the database")
    cursor = conn.cursor(dictionary=dictionary)
    try:
        yield cursor
        if commit:
            conn.commit()
    finally:
        cursor.close()
        conn.close()


def fetch_all(sql: str, params: Optional[Iterable[Any]] = None) -> list:
    with get_cursor(dictionary=True) as cursor:
        cursor.execute(sql, params or ())
        return cursor.fetchall()


def fetch_one(sql: str, params: Optional[Iterable[Any]] = None) -> Optional[dict]:
    with get_cursor(dictionary=True) as cursor:
        cursor.execute(sql, params or ())
        return cursor.fetchone()


def fetch_scalar(sql: str, params: Optional[Iterable[Any]] = None) -> Any:
    with get_cursor() as cursor:
        cursor.execute(sql, params or ())
        row = cursor.fetchone()
        return row[0] if row else None


def execute(sql: str, params: Optional[Iterable[Any]] = None) -> int:
    """Runs one write statement and commits. Returns cursor.lastrowid."""
    with get_cursor(commit=True) as cursor:
        cursor.execute(sql, params or ())
        return cursor.lastrowid
