import sqlite3


def init_db():

    conn = sqlite3.connect("database/voxa_meet.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS registrations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        phone TEXT,
        webinar TEXT,
        webinar_date TEXT,
        webinar_time TEXT,
        platform TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_registration(
    name,
    email,
    phone,
    webinar,
    webinar_date,
    webinar_time,
    platform
):

    conn = sqlite3.connect("database/voxa_meet.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO registrations
    (
        name,
        email,
        phone,
        webinar,
        webinar_date,
        webinar_time,
        platform
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        name,
        email,
        phone,
        webinar,
        webinar_date,
        webinar_time,
        platform
    ))

    conn.commit()
    conn.close()