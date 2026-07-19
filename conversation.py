# ==========================================
# Conversation Manager
# ==========================================

# بيانات المستخدمين داخل المحادثة
CONVERSATIONS = {}


def create(user_id):
    """
    إنشاء جلسة جديدة للمستخدم.
    """
    if user_id not in CONVERSATIONS:
        CONVERSATIONS[user_id] = {
            "state": "START",
            "data": {}
        }


def set_state(user_id, state):
    """
    تغيير حالة المستخدم.
    """
    create(user_id)
    CONVERSATIONS[user_id]["state"] = state


def get_state(user_id):
    """
    الحصول على حالة المستخدم.
    """
    create(user_id)
    return CONVERSATIONS[user_id]["state"]


def set_data(user_id, key, value):
    """
    حفظ بيانات مؤقتة.
    """
    create(user_id)
    CONVERSATIONS[user_id]["data"][key] = value


def get_data(user_id, key, default=None):
    """
    استرجاع بيانات مؤقتة.
    """
    create(user_id)
    return CONVERSATIONS[user_id]["data"].get(key, default)


def get_all_data(user_id):
    """
    استرجاع جميع البيانات المؤقتة.
    """
    create(user_id)
    return CONVERSATIONS[user_id]["data"]


def clear_data(user_id):
    """
    حذف البيانات المؤقتة فقط.
    """
    create(user_id)
    CONVERSATIONS[user_id]["data"] = {}


def reset(user_id):
    """
    إعادة المستخدم إلى البداية.
    """
    CONVERSATIONS[user_id] = {
        "state": "START",
        "data": {}
    }


def delete(user_id):
    """
    حذف الجلسة بالكامل.
    """
    CONVERSATIONS.pop(user_id, None)


def exists(user_id):
    """
    هل للمستخدم جلسة؟
    """
    return user_id in CONVERSATIONS
