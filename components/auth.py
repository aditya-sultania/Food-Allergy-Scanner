import sqlite3
import bcrypt

DB_NAME = "database/allergy_scanner.db"


def hash_password(password):
    return bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    ).decode()

def verify_password(password, hashed_password):
    return bcrypt.checkpw(
        password.encode(),
        hashed_password.encode()
    )

def register_user(username, email, password):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO users(username,email,password)
            VALUES(?,?,?)
            """,
            (
                username,
                email,
                hash_password(password),
            ),
        )

        conn.commit()

        # Return the newly created user's id and username
        return {
            "id": cursor.lastrowid,
            "username": username
        }

    except sqlite3.IntegrityError:
        return None

    finally:
        conn.close()


def login_user(username, password):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, username, password
        FROM users
        WHERE username=?
        """,
        (username,)
    )

    user = cursor.fetchone()

    conn.close()

    if user and verify_password(password, user[2]):
        return user[:2]

    return None