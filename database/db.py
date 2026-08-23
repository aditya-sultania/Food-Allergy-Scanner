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