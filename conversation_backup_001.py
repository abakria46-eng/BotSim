# ==========================================
# Conversation Manager
# ==========================================

# حالات المستخدمين داخل المحادثة
USER_STATES = {}


def set_state(user_id, state):
    """
    تعيين حالة المستخدم.
    """
    USER_STATES[user_id] = state


def get_state(user_id):
    """
    الحصول على حالة المستخدم.
    """
    return USER_STATES.get(user_id, "START")


def clear_state(user_id):
    """
    حذف حالة المستخدم.
    """
    USER_STATES.pop(user_id, None)


def has_state(user_id):
    """
    التحقق من وجود حالة للمستخدم.
    """
    return user_id in USER_STATES
