import sqlite3

from constants import DB_FILE_PATH


def get_db_connection() -> sqlite3.Connection:
    """
    Establishes a connection to the SQLite database.

    :return: A sqlite3.Connection object
    """
    conn = sqlite3.connect(DB_FILE_PATH)
    # This allows us to access columns by name like a dictionary
    conn.row_factory = sqlite3.Row
    return conn


def initialise_db():
    """Creates the necessary tables for the task manager if they do not exist."""
    # Ensure the directory for the database file exists
    DB_FILE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = get_db_connection()
    cursor = connection.cursor()

    # Create Users Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL,
            is_admin BOOLEAN DEFAULT 0
        )
    """)

    # Create Tasks Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            assigned_by TEXT NOT NULL,
            assigned_to TEXT NOT NULL,
            title TEXT NOT NULL,
            description TEXT,
            date_assigned TEXT NOT NULL,
            due_date TEXT NOT NULL,
            is_complete BOOLEAN DEFAULT 0,
            FOREIGN KEY (assigned_by) REFERENCES users (username),
            FOREIGN KEY (assigned_to) REFERENCES users (username)
        )
    """)

    connection.commit()
    connection.close()
    print("Database initialised successfully.")


if __name__ == "__main__":
    initialise_db()
