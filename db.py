import sqlite3

DB_PATH = "reviews.db"


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    return conn


def init_db():
    with _connect() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS reviews (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                title       TEXT    NOT NULL,
                author      TEXT    NOT NULL,
                rating      INTEGER NOT NULL CHECK(rating BETWEEN 1 AND 5),
                genre       TEXT    DEFAULT '',
                review_text TEXT    NOT NULL,
                date_read   TEXT    DEFAULT '',
                cover_url   TEXT    DEFAULT '',
                created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """
        )


def add_review(title, author, rating, genre, review_text, date_read, cover_url):
    with _connect() as conn:
        conn.execute(
            "INSERT INTO reviews (title,author,rating,genre,review_text,date_read,cover_url) "
            "VALUES (?,?,?,?,?,?,?)",
            (title, author, rating, genre, review_text, date_read, cover_url),
        )


def update_review(rid, title, author, rating, genre, review_text, date_read, cover_url):
    with _connect() as conn:
        conn.execute(
            "UPDATE reviews SET title=?,author=?,rating=?,genre=?,review_text=?,"
            "date_read=?,cover_url=?,updated_at=CURRENT_TIMESTAMP WHERE id=?",
            (title, author, rating, genre, review_text, date_read, cover_url, rid),
        )


def delete_review(rid):
    with _connect() as conn:
        conn.execute("DELETE FROM reviews WHERE id=?", (rid,))


def get_all():
    with _connect() as conn:
        return conn.execute("SELECT * FROM reviews ORDER BY created_at DESC").fetchall()


def get_one(rid):
    with _connect() as conn:
        return conn.execute("SELECT * FROM reviews WHERE id=?", (rid,)).fetchone()


def search(query):
    with _connect() as conn:
        like = f"%{query}%"
        return conn.execute(
            "SELECT * FROM reviews WHERE title LIKE ? OR author LIKE ? "
            "OR review_text LIKE ? OR genre LIKE ? ORDER BY created_at DESC",
            (like, like, like, like),
        ).fetchall()


def get_genres():
    with _connect() as conn:
        rows = conn.execute(
            "SELECT DISTINCT genre FROM reviews WHERE genre!='' ORDER BY genre"
        ).fetchall()
        return [r["genre"] for r in rows]


def get_by_genre(genre):
    with _connect() as conn:
        return conn.execute(
            "SELECT * FROM reviews WHERE genre=? ORDER BY created_at DESC", (genre,)
        ).fetchall()


def count():
    with _connect() as conn:
        return conn.execute("SELECT COUNT(*) c FROM reviews").fetchone()["c"]
