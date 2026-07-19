ADMIN_SESSIONS = set()


def login(user_id):
    ADMIN_SESSIONS.add(str(user_id))


def logout(user_id):
    ADMIN_SESSIONS.discard(str(user_id))


def is_logged_in(user_id):
    return str(user_id) in ADMIN_SESSIONS
