from commands.registry import get_command
from commands.general import load_general_commands


load_general_commands()


def process_command(user_id, message):

    message = message.strip().lower()

    response = get_command(message)

    if response:
        return response

    return "❓ لم أفهم الأمر. اكتب /help للمساعدة."
