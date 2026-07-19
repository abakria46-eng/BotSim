from commands.general import GENERAL_COMMANDS


def process_command(user_id, message):
    message = message.strip().lower()

    return GENERAL_COMMANDS.get(
        message,
        "❓ لم أفهم الأمر. اكتب /help للمساعدة."
    )
