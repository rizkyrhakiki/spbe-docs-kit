"""Synthetic report service for learning code-based documentation; not production auth."""

import sqlite3
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Actor:
    user_id: int
    role: str


def demo_connection():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.executescript(Path(__file__).with_name("schema.sql").read_text())
    connection.executemany(
        "INSERT INTO users (id, display_name) VALUES (?, ?)",
        [(1, "Operator Demo A"), (2, "Operator Demo B"), (3, "Admin Demo")],
    )
    connection.commit()
    return connection


class ReportService:
    def __init__(self, connection):
        self.connection = connection

    def create(self, actor, title):
        if actor.role not in {"operator", "admin"}:
            raise PermissionError("Peran tidak dapat membuat laporan")
        title = title.strip()
        if not title:
            raise ValueError("Judul wajib diisi")
        cursor = self.connection.execute(
            "INSERT INTO reports (owner_id, title) VALUES (?, ?)",
            (actor.user_id, title),
        )
        self.connection.commit()
        return cursor.lastrowid

    def get(self, actor, report_id):
        row = self.connection.execute(
            "SELECT id, owner_id, title, status FROM reports WHERE id = ?",
            (report_id,),
        ).fetchone()
        if row is None:
            raise LookupError("Laporan tidak ditemukan")
        if actor.role != "admin" and row["owner_id"] != actor.user_id:
            raise PermissionError("Laporan milik pengguna lain")
        return dict(row)

    def submit(self, actor, report_id):
        report = self.get(actor, report_id)
        if report["status"] != "draft":
            raise ValueError("Hanya laporan draft yang dapat diajukan")
        self.connection.execute(
            "UPDATE reports SET status = 'submitted' WHERE id = ?", (report_id,)
        )
        self.connection.commit()
