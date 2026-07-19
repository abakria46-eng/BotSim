from modules.commands import process_command
from modules.users import add_user
from modules.middleware import MiddlewareManager
from modules.log_middleware import log_middleware
from context import Context


class BotEngine:

    def __init__(self):
        self.middleware = MiddlewareManager()
        self.middleware.add(log_middleware)

    def process_message(self, user_id, message, name="Unknown"):

        add_user(user_id, name)

        ctx = Context(
            user_id=user_id,
            message=message,
            name=name
        )

        self.middleware.run(ctx)

        return process_command(user_id, message)
