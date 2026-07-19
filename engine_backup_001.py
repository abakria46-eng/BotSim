from modules.commands import process_command
from modules.users import add_user
from modules.middleware import MiddlewareManager
from modules.log_middleware import log_middleware
from context import Context
from error_handler import handle_error
from modules.auth import authenticate


class BotEngine:

    def __init__(self):
        self.middleware = MiddlewareManager()
        self.middleware.add(log_middleware)

    def process_message(self, user_id, message, name="Unknown"):

        try:

            add_user(user_id, name)

            ctx = Context(
                user_id=user_id,
                message=message,
                name=name
            )

            self.middleware.run(ctx)

            if message.startswith(".admin "):

                secret = message[len(".admin "):].strip()

                if authenticate(user_id, secret):
                    return (
                        "🔐 تم تسجيل الدخول بنجاح.\n\n"
                        "مرحبًا بك في لوحة المطور.\n\n"
                        "1. 👥 المستخدمون\n"
                        "2. 📊 الإحصائيات\n"
                        "3. 📢 رسالة جماعية\n"
                        "4. ⚙️ الإعدادات\n"
                        "5. 🔄 إعادة تحميل النظام\n"
                        "6. 🚪 تسجيل الخروج"
                    )

                return "⛔ رمز المطور أو الهوية غير صحيحة."

            return process_command(user_id, message)

        except Exception as error:

            return handle_error(error)
