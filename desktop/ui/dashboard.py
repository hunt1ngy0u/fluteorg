"""
Data for the Home (dashboard) page.

Plain arguments in, plain data out (CLAUDE.md rule 1).  All dashboard SQL
lives in this one module (rule 3).  Only IDs, titles and counts are read;
nothing here logs or returns text of the user's pages.
"""

from datetime import date, timedelta

from sqlalchemy import text

# (key, statuses, icon) in display order. Matches docs/DESIGN.md section 3.2.
STATUS_GROUPS = (
    ("learning", (1, 2), "book-open"),
    ("review", (3, 4), "refresh-cw"),
    ("known", (5,), "check"),
    ("mastered", (99,), "badge-check"),
)


def status_counts(session):
    "Return {'learning': n, 'review': n, 'known': n, 'mastered': n}."
    rows = session.execute(
        text("SELECT WoStatus, COUNT(*) FROM words GROUP BY WoStatus")
    ).all()
    by_status = {int(status): int(count) for status, count in rows}
    return {
        key: sum(by_status.get(s, 0) for s in statuses)
        for key, statuses, _icon in STATUS_GROUPS
    }


def _progress(current_order, pages):
    "Percent of pages reached, 0..100."
    if not pages:
        return 0
    return max(0, min(100, round(100 * (current_order or 1) / pages)))


def _book_rows(session, sql, limit, opened):
    rows = session.execute(text(sql), {"n": limit}).all()
    return [
        {
            "id": r.id,
            "title": r.title,
            "language": r.language,
            "page": r.current_order or 1,
            "pages": r.pages,
            "percent": _progress(r.current_order, r.pages),
            "opened": opened,
        }
        for r in rows
    ]


_BOOK_COLUMNS = """
    b.BkID AS id, b.BkTitle AS title, l.LgName AS language,
    (SELECT COUNT(*) FROM texts t2 WHERE t2.TxBkID = b.BkID) AS pages,
    (SELECT t3.TxOrder FROM texts t3 WHERE t3.TxID = b.BkCurrentTxID)
        AS current_order
"""


def recently_read_books(session, limit=6):
    "Books that have been opened, most recently read first."
    sql = f"""
    SELECT {_BOOK_COLUMNS}, MAX(t.TxStartDate) AS last_read
    FROM books b
    JOIN languages l ON l.LgID = b.BkLgID
    JOIN texts t ON t.TxBkID = b.BkID
    WHERE b.BkArchived = 0 AND t.TxStartDate IS NOT NULL
    GROUP BY b.BkID
    ORDER BY last_read DESC
    LIMIT :n
    """  # nosec - no user input in the f-string
    return _book_rows(session, sql, limit, opened=True)


def newest_books(session, limit=6):
    "Active books, newest first."
    sql = f"""
    SELECT {_BOOK_COLUMNS}
    FROM books b
    JOIN languages l ON l.LgID = b.BkLgID
    WHERE b.BkArchived = 0
    ORDER BY b.BkID DESC
    LIMIT :n
    """  # nosec
    return _book_rows(session, sql, limit, opened=False)


def words_read_per_day(session, days=14, today=None):
    "Return [(iso_date, words_read)] for the last `days` days, zeros included."
    today = today or date.today()
    start = today - timedelta(days=days - 1)
    rows = session.execute(
        text(
            """
            SELECT strftime('%Y-%m-%d', WrReadDate) AS d, SUM(WrWordCount)
            FROM wordsread
            WHERE WrReadDate >= :start
            GROUP BY d
            """
        ),
        {"start": start.isoformat()},
    ).all()
    found = {d: int(total) for d, total in rows}
    out = []
    for offset in range(days):
        day = (start + timedelta(days=offset)).isoformat()
        out.append((day, found.get(day, 0)))
    return out


def count_rows(session, table):
    "Row count of one of our known tables."
    if table not in ("books", "languages"):
        raise ValueError(table)
    return int(session.execute(text(f"SELECT COUNT(*) FROM {table}")).scalar())  # nosec


def build(session, tutorial_book_id=None, language_name=None, today=None):
    "Everything the Home page template needs."
    have_languages = count_rows(session, "languages") > 0
    have_books = count_rows(session, "books") > 0
    recent = recently_read_books(session)
    shown = {recent[0]["id"]} if recent else set()
    others = recent[1:]
    for book in newest_books(session, limit=10):
        if len(others) >= 5:
            break
        if book["id"] not in shown and book not in others:
            others.append(book)
    if not language_name and recent:
        language_name = recent[0]["language"]
    activity = words_read_per_day(session, today=today)
    return {
        "have_languages": have_languages,
        "have_books": have_books,
        "language_name": language_name,
        "counts": status_counts(session),
        "continue_book": recent[0] if recent else None,
        "recent_books": others[:5],
        "tutorial_book_id": tutorial_book_id,
        "activity": {
            "labels": [d for d, _ in activity],
            "values": [v for _, v in activity],
            "total": sum(v for _, v in activity),
        },
    }
