from modules.auth import logout_admin


def handle_admin(user_id, message):

    if message == "1":
        return "👥 المستخدمون\n\nسيتم عرض قائمة المستخدمين قريبًا."

    elif message == "2":
        return "📊 الإحصائيات\n\nسيتم عرض الإحصائيات قريبًا."

    elif message == "3":
        return "📢 الرسالة الجماعية\n\nسيتم تطويرها قريبًا."

    elif message == "4":
        return "⚙️ الإعدادات\n\nسيتم تطويرها قريبًا."

    elif message == "5":
        return "🔄 تمت إعادة تحميل النظام."

    elif message == "6":
        logout_admin(user_id)
        return "🚪 تم تسجيل الخروج من لوحة المطور."

    return (
        "🔐 لوحة المطور\n\n"
        "1. 👥 المستخدمون\n"
        "2. 📊 الإحصائيات\n"
        "3. 📢 رسالة جماعية\n"
        "4. ⚙️ الإعدادات\n"
        "5. 🔄 إعادة تحميل النظام\n"
        "6. 🚪 تسجيل الخروج"
    )
