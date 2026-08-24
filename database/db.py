import sqlite3

DB_NAME = "database/allergy_scanner.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS allergies (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        allergy TEXT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS scan_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_name TEXT NOT NULL,
            risk TEXT NOT NULL,
            summary TEXT,
            scanned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
        """)

    conn.commit()
    conn.close()


def save_allergies(user_id, allergies):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM allergies WHERE user_id=?",
        (user_id,)
    )

    for allergy in allergies:

        cursor.execute(
            """
            INSERT INTO allergies(user_id, allergy)
            VALUES(?,?)
            """,
            (
                user_id,
                allergy,
            ),
        )



    conn.commit()
    conn.close()


def get_allergies(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT allergy
        FROM allergies
        WHERE user_id=?
        """,
        (user_id,)
    )

    rows = cursor.fetchall()

    conn.close()

    return [row[0] for row in rows]


def save_scan(user_id, product_name, risk, summary):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO scan_history(
            user_id,
            product_name,
            risk,
            summary
        )
        VALUES(?,?,?,?)
        """,
        (
            user_id,
            product_name,
            risk,
            summary,
        ),
    )

    conn.commit()
    conn.close()


def get_recent_scans(user_id, limit=5):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT product_name,
               risk,
               summary,
               scanned_at
        FROM scan_history
        WHERE user_id=?
        ORDER BY scanned_at DESC
        LIMIT ?
        """,
        (user_id, limit),
    )

    rows = cursor.fetchall()

    conn.close()

    return rows