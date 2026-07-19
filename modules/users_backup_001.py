from database import connect


def add_user(facebook_id, name):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO users (facebook_id, name)
        VALUES (?, ?)
    """, (facebook_id, name))

    conn.commit()
    conn.close()


def get_user(facebook_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM users
        WHERE facebook_id = ?
    """, (facebook_id,))

    user = cursor.fetchone()

    conn.close()

    return user
