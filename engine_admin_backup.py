from modules.commands import process_command
from modules.users import add_user
from modules.middleware import MiddlewareManager
from modules.log_middleware import log_middleware
from context import Context
from error_handler import handle_error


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

            return process_command(user_id, message)

        except Exception as error:

            return handle_error(error)
