import config
from modules.admin_session import login, logout, is_logged_in


def authenticate(user_id, secret):

    if (
        str(user_id) == str(config.DEVELOPER_ID)
        and secret == config.DEVELOPER_SECRET
    ):
        login(user_id)
        return True

    return False


def is_admin(user_id):

    return is_logged_in(user_id)


def logout_admin(user_id):

    logout(user_id)
